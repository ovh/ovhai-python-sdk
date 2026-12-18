from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.automatic_scaling_strategy_custom_metrics_aggregation_type import (
    AutomaticScalingStrategyCustomMetricsAggregationType,
)
from ..models.automatic_scaling_strategy_custom_metrics_format import (
    AutomaticScalingStrategyCustomMetricsFormat,
)
from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="AutomaticScalingStrategyCustomMetrics")


@_attrs_define
class AutomaticScalingStrategyCustomMetrics:
    """
    Attributes:
        aggregation_type (AutomaticScalingStrategyCustomMetricsAggregationType | Unset): One of the following
            aggregation types : AVERAGE, SUM, MAX, MIN. (Default: AVERAGE, Optional) Example: AVERAGE.
        api_url (str | Unset): Full URL of the API operation to call to get the metric value. Specific <SELF>
            placeholder can be given whenever metrics API is served by the deployed app itself (e.g :
            http://<SELF>:6000/metrics) Example: http://<SELF>:6000/metrics.
        format_ (AutomaticScalingStrategyCustomMetricsFormat | Unset): One of the following formats: JSON, XML, YAML,
            PROMETHEUS. (Default: JSON, Optional)
        target_value (float | Unset): Target value to scale on
        value_location (str | Unset): The location of the metric value in the response payload. The value is format
            specific, see https://keda.sh/docs/2.16/scalers/metrics-api/#trigger-specification for details
    """

    aggregation_type: AutomaticScalingStrategyCustomMetricsAggregationType | Unset = (
        UNSET
    )
    api_url: str | Unset = UNSET
    format_: AutomaticScalingStrategyCustomMetricsFormat | Unset = UNSET
    target_value: float | Unset = UNSET
    value_location: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aggregation_type: str | Unset = UNSET
        if not isinstance(self.aggregation_type, Unset):
            aggregation_type = self.aggregation_type.value

        api_url = self.api_url

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_.value

        target_value = self.target_value

        value_location = self.value_location

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if aggregation_type is not UNSET:
            field_dict["aggregationType"] = aggregation_type
        if api_url is not UNSET:
            field_dict["apiUrl"] = api_url
        if format_ is not UNSET:
            field_dict["format"] = format_
        if target_value is not UNSET:
            field_dict["targetValue"] = target_value
        if value_location is not UNSET:
            field_dict["valueLocation"] = value_location

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        _aggregation_type = d.pop("aggregationType", UNSET)
        aggregation_type: AutomaticScalingStrategyCustomMetricsAggregationType | Unset
        if isinstance(_aggregation_type, Unset):
            aggregation_type = UNSET
        else:
            aggregation_type = AutomaticScalingStrategyCustomMetricsAggregationType(
                _aggregation_type
            )

        api_url = d.pop("apiUrl", UNSET)

        _format_ = d.pop("format", UNSET)
        format_: AutomaticScalingStrategyCustomMetricsFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = AutomaticScalingStrategyCustomMetricsFormat(_format_)

        target_value = d.pop("targetValue", UNSET)

        value_location = d.pop("valueLocation", UNSET)

        automatic_scaling_strategy_custom_metrics = cls(
            aggregation_type=aggregation_type,
            api_url=api_url,
            format_=format_,
            target_value=target_value,
            value_location=value_location,
        )

        automatic_scaling_strategy_custom_metrics.additional_properties = d
        return automatic_scaling_strategy_custom_metrics

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
