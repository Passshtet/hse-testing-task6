from ru.hse.OperationResponse import OperationResponse


def test_nested_response_with_separator_in_text():
    response = OperationResponse.from_string("4|3|5|1|left|right")
    assert response.code == OperationResponse.INCORRECT_RESPONSE
    assert response.body.code == OperationResponse.UNDEFINED_ERROR
    assert response.body.body == "left|right"
    assert str(response) == "INCORRECT RESPONCE[UNDEFINED ERROR[left|right]]"
    assert response.to_result_string() == "4|3|5|1|left|right"


def test_invalid_numeric_payload_keeps_original_message():
    message = "0|2|not-base64"
    response = OperationResponse.from_string(message)
    assert response.code == OperationResponse.UNDEFINED_ERROR
    assert response.body == message
