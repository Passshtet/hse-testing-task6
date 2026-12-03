import os
import time
import socket
import pytest
import shutil
from subprocess import Popen, PIPE, TimeoutExpired  # nosec B404
from pathlib import Path
from uuid import uuid4

from ru.hse.client.Client import Client


def _wait_port(process, host: str, port: int, timeout_s: float = 10.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(
                f"Java завершилась до запуска сервера, код {process.returncode}"
            )
        try:
            with socket.create_connection((host, port), timeout=0.3):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"Server did not start on {host}:{port} within {timeout_s}s")


class TestServerClientSystem:
    @pytest.fixture(scope="module")
    def server_url(self, tmp_path_factory):
        external_url = os.getenv("SERVER_URL")
        if external_url:
            yield external_url
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"

        java = shutil.which("java")
        if java is None:
            pytest.fail("Для системных тестов нужна Java")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        with Popen(  # nosec B603
            [java, "-jar", str(jar_path), str(port)],
            cwd=tmp_path_factory.mktemp("accounts"),
            stdin=PIPE,
            text=True,
        ) as process:
            try:
                _wait_port(process, "localhost", port, timeout_s=12)
                yield f"http://localhost:{port}"
            finally:
                try:
                    process.communicate("stop\n", timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.communicate()

    @pytest.fixture
    def client(self, server_url):
        return Client(server_url, None)

    def test_client_register_success(self, client, correct_password):
        # arrange
        rand_value = uuid4().hex
        login = f"register_{rand_value}"

        # act
        account = client.register(login, correct_password)

        # assert
        assert account is not None
        assert isinstance(account.active_session, int)
        assert account.active_session >= 0

        assert client.logout(account)

    def test_client_login_success(self, client, correct_password):
        # arrange
        rand_value = uuid4().hex
        login = f"relogin_{rand_value}"
        account = client.register(login, correct_password)
        assert client.logout(account)

        # act
        account = client.login(login, correct_password)

        # assert
        assert account is not None
        assert isinstance(account.active_session, int)
        assert account.active_session >= 0

        assert client.logout(account)

    def test_balance_after_deposit_and_withdrawal(self, client, correct_password):
        account = client.register(f"balance_{uuid4().hex}", correct_password)
        assert account is not None
        try:
            before = client.get_balance(account)
            assert client.deposit(account, 20.0) == pytest.approx(before + 20.0)
            assert client.withdraw(account, 5.0) == pytest.approx(before + 15.0)
            assert client.get_balance(account) == pytest.approx(before + 15.0)
        finally:
            client.logout(account)
