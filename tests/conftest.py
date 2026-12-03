from secrets import token_urlsafe

import pytest


@pytest.fixture
def correct_password():
    return token_urlsafe(16)


@pytest.fixture
def incorrect_password():
    return token_urlsafe(16)
