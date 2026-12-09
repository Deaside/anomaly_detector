from typing import Annotated, Self

from pydantic import AwareDatetime, BaseModel, Field, FiniteFloat, model_validator

MIN_OBSERVATIONS = 5
MAX_OBSERVATIONS = 100


class DetectionRequest(BaseModel):
    metric_name: Annotated[str, Field(min_length=1)]
    start_time: AwareDatetime
    interval_seconds: Annotated[int, Field(gt=0)]
    values: Annotated[
        list[FiniteFloat],
        Field(min_length=MIN_OBSERVATIONS, max_length=MAX_OBSERVATIONS),
    ]


class Anomaly(BaseModel):
    index: Annotated[int, Field(ge=0)]
    timestamp: AwareDatetime
    value: FiniteFloat


class DetectionResponse(BaseModel):
    metric_name: Annotated[str, Field(min_length=1)]
    algorithm: Annotated[str, Field(min_length=1)]
    total_count: Annotated[int, Field(ge=MIN_OBSERVATIONS, le=MAX_OBSERVATIONS)]
    anomaly_count: Annotated[int, Field(ge=0)]
    anomalies: list[Anomaly]

    @model_validator(mode="after")
    def check_val(self) -> Self:
        if len(self.anomalies) != self.anomaly_count:
            raise ValueError("Anomaly count does not match the number of anomalies")
        if self.anomaly_count > self.total_count:
            raise ValueError("Anomaly count exceeds total count")
        for anomaly in self.anomalies:
            if anomaly.index >= self.total_count:
                raise ValueError("index is incorrect")
        return self
