# Диагностика до исправлений

В первом прогоне использованы файлы из задания. Во втором в копии исправлен только отступ перед `def call_register`. Номера строк относятся к исходникам. Для Black приведён итог вместо полного форматирующего diff, для Bandit — правило и место срабатывания.

## Исходный проект

### Black

```text
would reformat src/ru/hse/Account.py
would reformat src/ru/hse/IAccountDataSource.py
would reformat src/ru/hse/IAuthorizationSource.py
would reformat src/ru/hse/OperationException.py
would reformat src/ru/hse/OperationResponse.py
error: cannot format src/ru/hse/client/AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
would reformat src/ru/hse/client/ApiClient.py
would reformat src/ru/hse/client/Client.py
would reformat tests/ru/hse/client/TestServerClientSystem.py
would reformat tests/ru/hse/client/TestServerlessAccountManagerAuth.py
would reformat tests/ru/hse/client/TestServerlessAccountModuleData.py
would reformat tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
would reformat tests/ru/hse/client/TestServerlessClientIntegrationData.py
12 files would be reformatted, 4 files would be left unchanged, 1 file would fail to reformat.
```

### Flake8

```text
src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters)
src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters)
src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:91:37: W292 no newline at end of file
src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
src/ru/hse/client/AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level
src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters)
src/ru/hse/client/Client.py:103:28: W292 no newline at end of file
```

### CCR001

```text
src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
```

### Pyrefly

```text
INFO Checking project configured at `pyrefly.toml`
ERROR Could not find name `random` [unknown-name]
--> src/ru/hse/Account.py:15:13
ERROR Cannot set item in `list[None]` [unsupported-operation]
--> src/ru/hse/Account.py:17:13
ERROR Expected a callable, got `str` [not-callable]
--> src/ru/hse/OperationResponse.py:103:20
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
--> src/ru/hse/OperationResponse.py:114:9
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:42:13
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:48:17
ERROR Object of class `AccountManager` has no attribute `call_register` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:52:24
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:63:25
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:65:25
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
--> src/ru/hse/client/AccountManager.py:65:106
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:70:13
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:76:17
ERROR Object of class `AccountManager` has no attribute `call_login` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:80:24
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:92:25
ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
--> src/ru/hse/client/AccountManager.py:94:25
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
--> src/ru/hse/client/AccountManager.py:94:106
ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
--> src/ru/hse/client/AccountManager.py:97:55
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
--> src/ru/hse/client/AccountManager.py:117:1
ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
--> src/ru/hse/client/AccountManager.py:117:56
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
--> src/ru/hse/client/AccountManager.py:138:1
ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
--> src/ru/hse/client/AccountManager.py:138:48
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
--> src/ru/hse/client/AccountManager.py:153:5
ERROR Function declared to return `bool`, but one or more paths are missing an explicit `return` [bad-return]
--> src/ru/hse/client/AccountManager.py:153:43
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
--> src/ru/hse/client/AccountManager.py:174:63
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
--> src/ru/hse/client/AccountManager.py:174:64
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
--> src/ru/hse/client/AccountManager.py:174:107
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
--> src/ru/hse/client/AccountManager.py:177:1
ERROR Parse error: unindent does not match any outer indentation level [parse-error]
--> src/ru/hse/client/AccountManager.py:181:5
ERROR Parse error: Expected dedent, found end of file [parse-error]
--> src/ru/hse/client/AccountManager.py:184:1
WARN Cannot find type stubs for module `requests` [untyped-import]
--> src/ru/hse/client/ApiClient.py:5:8
ERROR Could not find name `timeout` [unknown-name]
--> src/ru/hse/client/ApiClient.py:31:16
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
--> src/ru/hse/client/ApiClient.py:33:28
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
--> src/ru/hse/client/ApiClient.py:41:9
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
--> src/ru/hse/client/Client.py:20:20
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
--> src/ru/hse/client/Client.py:23:19
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
--> src/ru/hse/client/Client.py:37:20
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
--> src/ru/hse/client/Client.py:40:19
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
--> src/ru/hse/client/Client.py:55:20
ERROR Object of class `AccountManager` has no attribute `logout` [missing-attribute]
--> src/ru/hse/client/Client.py:56:18
ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
--> src/ru/hse/client/Client.py:58:19
INFO 39 errors (1 warning)
```

### Vulture, src

```text
src/ru/hse/client/AccountManager.py:117: unindent does not match any outer indentation level at "def call_login(self, login: str, password: str) -> OperationResponse:"
src/ru/hse/Account.py:2: unused import 'Optional' (90% confidence)
src/ru/hse/Account.py:8: unused class 'Account' (60% confidence)
src/ru/hse/Account.py:19: unused method 'get_login' (60% confidence)
src/ru/hse/Account.py:22: unused method 'get_active_session' (60% confidence)
src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/Account.py:90: unused method 'init_data_storage' (60% confidence)
src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Optional' (90% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

### Vulture, src и tests

```text
tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)
```

### Bandit, src

```text
src/ru/hse/Account.py:15:12  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
src/ru/hse/OperationResponse.py:2:0  [B403:blacklist] Consider possible security implications associated with pickle module.
src/ru/hse/client/ApiClient.py:4:0  [B404:blacklist] Consider possible security implications associated with the subprocess module.
src/ru/hse/client/ApiClient.py:25:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:53:23  [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
src/ru/hse/client/ApiClient.py:49:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:69:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:81:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:94:15  [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
src/ru/hse/client/ApiClient.py:97:15  [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
src/ru/hse/client/ApiClient.py:105:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:125:23  [B113:request_without_timeout] Call to requests without timeout
Files skipped (1):
	src/ru/hse/client/AccountManager.py (syntax error while parsing AST from file)
```

### Bandit, tests

```text
tests/ru/hse/client/TestServerClientSystem.py:5:0  [B404:blacklist] Consider possible security implications associated with the subprocess module.
tests/ru/hse/client/TestServerClientSystem.py:35:18  [B607:start_process_with_partial_path] Starting a process with a partial executable path
tests/ru/hse/client/TestServerClientSystem.py:35:18  [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
tests/ru/hse/client/TestServerClientSystem.py:53:8  [B110:try_except_pass] Try, Except, Pass detected.
tests/ru/hse/client/TestServerClientSystem.py:65:16  [B110:try_except_pass] Try, Except, Pass detected.
tests/ru/hse/client/TestServerClientSystem.py:73:21  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
tests/ru/hse/client/TestServerClientSystem.py:80:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerClientSystem.py:81:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerClientSystem.py:87:21  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
tests/ru/hse/client/TestServerClientSystem.py:96:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerClientSystem.py:97:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:35:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:36:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:42:29  [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:62:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:63:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67:12  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:68:12  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:75:29  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:92:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:93:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:94:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:95:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:100:29  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:119:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:120:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:122:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:124:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:132:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:149:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:156:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:173:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:174:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:176:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:177:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:178:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:202:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:203:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:205:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:206:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:207:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:220:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:221:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:222:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:224:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:235:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:236:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:239:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:250:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:251:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:252:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:269:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:270:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:272:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:274:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:290:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:291:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:292:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:293:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:294:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:307:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:308:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:309:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:310:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:311:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:317:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:338:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:339:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:340:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:341:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:28:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:29:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:49:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:50:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:51:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:52:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:53:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:81:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:82:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:83:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:97:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:98:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:99:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:120:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:121:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:122:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:149:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:150:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:151:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:152:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:153:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:180:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:183:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:186:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:201:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:204:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:207:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:228:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:229:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:230:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:231:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:232:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:260:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:261:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:262:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:272:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:22:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:37:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:47:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:62:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:67:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:91:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:111:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:117:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:136:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:138:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:143:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:157:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:158:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:164:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:180:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:207:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:208:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:213:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:236:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:237:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:238:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:21:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:38:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:43:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:66:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:67:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:77:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:100:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:101:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:106:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:123:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:128:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:147:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:152:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:176:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:177:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:183:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:212:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:222:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:242:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:252:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:281:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:286:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:306:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:307:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:308:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:313:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:333:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:338:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:364:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:370:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:392:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:393:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:399:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:426:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:436:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:457:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:459:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:470:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:499:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
Files skipped (0):
```

### Сбор тестов pytest

```text
ERROR tests/ru/hse/client/TestServerClientSystem.py
ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
17 tests collected, 4 errors in 0.16s
```

## После исправления одного отступа

### Black

```text
would reformat src/ru/hse/Account.py
would reformat src/ru/hse/IAccountDataSource.py
would reformat src/ru/hse/IAuthorizationSource.py
would reformat src/ru/hse/OperationException.py
would reformat src/ru/hse/OperationResponse.py
would reformat src/ru/hse/client/AccountManager.py
would reformat src/ru/hse/client/ApiClient.py
would reformat src/ru/hse/client/Client.py
would reformat tests/ru/hse/client/TestServerClientSystem.py
would reformat tests/ru/hse/client/TestServerlessAccountManagerAuth.py
would reformat tests/ru/hse/client/TestServerlessAccountModuleData.py
would reformat tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
would reformat tests/ru/hse/client/TestServerlessClientIntegrationData.py
13 files would be reformatted, 4 files would be left unchanged.
```

### Flake8

```text
src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters)
src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters)
src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:91:37: W292 no newline at end of file
src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
src/ru/hse/client/AccountManager.py:1:1: F401 'atexit' imported but unused
src/ru/hse/client/AccountManager.py:2:1: F401 'threading' imported but unused
src/ru/hse/client/AccountManager.py:4:1: F401 'collections' imported but unused
src/ru/hse/client/AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src/ru/hse/client/AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src/ru/hse/client/AccountManager.py:19:80: E501 line too long (93 > 79 characters)
src/ru/hse/client/AccountManager.py:32:80: E501 line too long (87 > 79 characters)
src/ru/hse/client/AccountManager.py:34:80: E501 line too long (97 > 79 characters)
src/ru/hse/client/AccountManager.py:36:80: E501 line too long (93 > 79 characters)
src/ru/hse/client/AccountManager.py:42:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:48:80: E501 line too long (120 > 79 characters)
src/ru/hse/client/AccountManager.py:65:80: E501 line too long (115 > 79 characters)
src/ru/hse/client/AccountManager.py:70:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:76:80: E501 line too long (153 > 79 characters)
src/ru/hse/client/AccountManager.py:88:59: E225 missing whitespace around operator
src/ru/hse/client/AccountManager.py:94:80: E501 line too long (115 > 79 characters)
src/ru/hse/client/AccountManager.py:102:80: E501 line too long (82 > 79 characters)
src/ru/hse/client/AccountManager.py:106:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/AccountManager.py:114:80: E501 line too long (102 > 79 characters)
src/ru/hse/client/AccountManager.py:115:80: E501 line too long (90 > 79 characters)
src/ru/hse/client/AccountManager.py:126:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/AccountManager.py:135:80: E501 line too long (102 > 79 characters)
src/ru/hse/client/AccountManager.py:136:80: E501 line too long (90 > 79 characters)
src/ru/hse/client/AccountManager.py:142:80: E501 line too long (98 > 79 characters)
src/ru/hse/client/AccountManager.py:151:80: E501 line too long (98 > 79 characters)
src/ru/hse/client/AccountManager.py:155:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:159:80: E501 line too long (109 > 79 characters)
src/ru/hse/client/AccountManager.py:174:80: E501 line too long (121 > 79 characters)
src/ru/hse/client/AccountManager.py:183:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters)
src/ru/hse/client/Client.py:103:28: W292 no newline at end of file
```

### CCR001

```text
src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
```

### Pyrefly

```text
INFO Checking project configured at `pyrefly.toml`
ERROR Could not find name `random` [unknown-name]
--> src/ru/hse/Account.py:15:13
ERROR Cannot set item in `list[None]` [unsupported-operation]
--> src/ru/hse/Account.py:17:13
ERROR Expected a callable, got `str` [not-callable]
--> src/ru/hse/OperationResponse.py:103:20
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
--> src/ru/hse/OperationResponse.py:114:9
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
--> src/ru/hse/client/AccountManager.py:52:50
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
--> src/ru/hse/client/AccountManager.py:65:106
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
--> src/ru/hse/client/AccountManager.py:80:47
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
--> src/ru/hse/client/AccountManager.py:94:106
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
--> src/ru/hse/client/AccountManager.py:142:70
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
--> src/ru/hse/client/AccountManager.py:174:63
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
--> src/ru/hse/client/AccountManager.py:174:64
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
--> src/ru/hse/client/AccountManager.py:174:107
WARN Cannot find type stubs for module `requests` [untyped-import]
--> src/ru/hse/client/ApiClient.py:5:8
ERROR Could not find name `timeout` [unknown-name]
--> src/ru/hse/client/ApiClient.py:31:16
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
--> src/ru/hse/client/ApiClient.py:33:28
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
--> src/ru/hse/client/ApiClient.py:41:9
ERROR Cannot index into `Collection[OperationException]` [bad-index]
--> src/ru/hse/client/Client.py:23:19
ERROR Cannot index into `Collection[OperationException]` [bad-index]
--> src/ru/hse/client/Client.py:40:19
ERROR Cannot index into `Collection[OperationException]` [bad-index]
--> src/ru/hse/client/Client.py:58:19
INFO 18 errors (1 warning)
```

### Vulture, src

```text
src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence)
src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence)
src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
```

### Vulture, src и tests

```text
tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)
```

### Bandit, src

```text
src/ru/hse/Account.py:15:12  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
src/ru/hse/OperationResponse.py:2:0  [B403:blacklist] Consider possible security implications associated with pickle module.
src/ru/hse/client/AccountManager.py:29:4  [B107:hardcoded_password_default] Possible hardcoded password: ''
src/ru/hse/client/AccountManager.py:98:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
src/ru/hse/client/AccountManager.py:118:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
src/ru/hse/client/AccountManager.py:139:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
src/ru/hse/client/ApiClient.py:4:0  [B404:blacklist] Consider possible security implications associated with the subprocess module.
src/ru/hse/client/ApiClient.py:25:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:53:23  [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
src/ru/hse/client/ApiClient.py:49:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:69:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:81:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:94:15  [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
src/ru/hse/client/ApiClient.py:97:15  [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
src/ru/hse/client/ApiClient.py:105:23  [B113:request_without_timeout] Call to requests without timeout
src/ru/hse/client/ApiClient.py:125:23  [B113:request_without_timeout] Call to requests without timeout
Files skipped (0):
```

### Bandit, tests

```text
tests/ru/hse/client/TestServerClientSystem.py:5:0  [B404:blacklist] Consider possible security implications associated with the subprocess module.
tests/ru/hse/client/TestServerClientSystem.py:35:18  [B607:start_process_with_partial_path] Starting a process with a partial executable path
tests/ru/hse/client/TestServerClientSystem.py:35:18  [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
tests/ru/hse/client/TestServerClientSystem.py:53:8  [B110:try_except_pass] Try, Except, Pass detected.
tests/ru/hse/client/TestServerClientSystem.py:65:16  [B110:try_except_pass] Try, Except, Pass detected.
tests/ru/hse/client/TestServerClientSystem.py:73:21  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
tests/ru/hse/client/TestServerClientSystem.py:80:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerClientSystem.py:81:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerClientSystem.py:87:21  [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
tests/ru/hse/client/TestServerClientSystem.py:96:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerClientSystem.py:97:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:35:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:36:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:42:29  [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:62:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:63:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67:12  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:68:12  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:75:29  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:92:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:93:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:94:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:95:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:100:29  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:119:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:120:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:122:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:124:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:132:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:149:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:156:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:173:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:174:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:176:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:177:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:178:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:202:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:203:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:205:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:206:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:207:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:220:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:221:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:222:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:224:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:235:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:236:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:239:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:250:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:251:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:252:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:269:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:270:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:272:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:274:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:290:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:291:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:292:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:293:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:294:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:307:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:308:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:309:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:310:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:311:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:317:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:338:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:339:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:340:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:341:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:28:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:29:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:49:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:50:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:51:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:52:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:53:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:81:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:82:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:83:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:97:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:98:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:99:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:120:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:121:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:122:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:149:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:150:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:151:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:152:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:153:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:180:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:183:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:186:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:201:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:204:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:207:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:228:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:229:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:230:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:231:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:232:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:260:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:261:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:262:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessAccountModuleData.py:272:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:22:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:37:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:47:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:62:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:67:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:91:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:111:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:117:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:136:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:138:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:143:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:157:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:158:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:164:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:180:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:207:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:208:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:213:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:236:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:237:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:238:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:21:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:38:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:43:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:66:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:67:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:77:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:100:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:101:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:106:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:123:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:128:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:147:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:152:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:176:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:177:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:183:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:212:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:222:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:242:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:252:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:281:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:286:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:306:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:307:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:308:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:313:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:333:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:338:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:364:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:370:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:392:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:393:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:399:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:426:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:436:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:457:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:459:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
tests/ru/hse/client/TestServerlessClientIntegrationData.py:470:27  [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
tests/ru/hse/client/TestServerlessClientIntegrationData.py:499:8  [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
Files skipped (0):
```

### Сбор тестов pytest

```text
71 tests collected in 0.34s
```

