from pydantic import SecretStr, Field, validator

from .core import PullActionConfiguration, AuthActionConfiguration, ExecutableActionMixin


class AuthenticateConfig(AuthActionConfiguration, ExecutableActionMixin):
    token: SecretStr = Field(..., format="password")


class FetchSamplesConfig(PullActionConfiguration, ExecutableActionMixin):
    observations_to_extract: int = 20


DEFAULT_SUBJECT_TYPE = "truck"


class PullObservationsConfig(PullActionConfiguration):
    subject_type: str = Field(
        DEFAULT_SUBJECT_TYPE,
        title="Subject type",
        description=(
            "The EarthRanger subject type given to vehicles seen for the first time, for example car "
            "or truck. Defaults to truck. Vehicles already in EarthRanger keep their type."
        ),
    )

    @validator("subject_type", pre=True)
    def _blank_subject_type_is_the_default(cls, value):
        if isinstance(value, str):
            value = value.strip()
        return value or DEFAULT_SUBJECT_TYPE
