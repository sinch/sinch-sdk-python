from sinch.domains.voice.models.v2.svaml.internal.request.validate_svaml_batch_request import (
    ValidateSvamlBatchRequest,
)


def test_validate_svaml_batch_request_expects_parsed_input():
    """Test that the model correctly parses a full valid input."""
    model = ValidateSvamlBatchRequest(
        svaml={
            "commands": [{"command": "answer"}],
            "parameters": [{"name": "Alice"}],
            "batchOptions": {"maxCps": 5, "ttlSeconds": 90},
        },
        validation_type="STRICT",
    )

    assert model.svaml.commands[0].command == "answer"
    assert model.svaml.parameters == [{"name": "Alice"}]
    assert model.svaml.batch_options.max_cps == 5
    assert model.svaml.batch_options.ttl_seconds == 90
    assert model.validation_type == "STRICT"

    alias_dump = model.model_dump(by_alias=True, exclude_none=True)
    assert alias_dump["svaml"]["batchOptions"] == {
        "maxCps": 5,
        "ttlSeconds": 90,
    }
    assert alias_dump["validationType"] == "STRICT"


def test_validate_svaml_batch_request_expects_all_optionals_default_to_none():
    """Test that all optional fields default to None."""
    model = ValidateSvamlBatchRequest(
        svaml={
            "commands": [{"command": "answer"}],
            "parameters": [{"name": "Alice"}],
        }
    )

    assert model.validation_type is None
    assert model.svaml.batch_options is None
