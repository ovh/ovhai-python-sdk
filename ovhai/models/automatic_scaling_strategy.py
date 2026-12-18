from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.automatic_scaling_strategy_resource_type import (
    AutomaticScalingStrategyResourceType,
)
from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.automatic_scaling_strategy_custom_metrics import (
        AutomaticScalingStrategyCustomMetrics,
    )


T = TypeVar("T", bound="AutomaticScalingStrategy")


@_attrs_define
class AutomaticScalingStrategy:
    """
    Attributes:
        average_usage_target (int | None | Unset): The average resource usage threshold that the app upscale or
            downscale will be triggered from (in %)
        cooldown_period_seconds (int | None | Unset): Number of seconds to wait before scaling app to 0 whenever there
            are no more HTTP/gRPC requests made to it. Only applies when replicas_min=0
        custom_metrics (AutomaticScalingStrategyCustomMetrics | Unset):
        replicas_max (int | Unset): Maximum number of replicas
        replicas_min (int | Unset): Minimum number of replicas. Setting this to 0 will result in app having no running
            replica after cooldown_period_seconds and app will be scaled back from 0 to 1 when there are incoming HTTP/gRPC
            requests to it. BEWARE: scaling back from 0 successfully is subject to available infrastructure on OVH side!
        resource_type (AutomaticScalingStrategyResourceType | Unset): Type of the resource to base the automatic scaling
            on
        scale_down_stabilization_window_seconds (int | None | Unset): Number of seconds for which past recommendations
            should be considered while scaling down. Must be greater than or equal to zero and less than or equal to 3600
            (one hour).
        scale_up_stabilization_window_seconds (int | None | Unset): Number of seconds for which past recommendations
            should be considered while scaling up. Must be greater than or equal to zero and less than or equal to 3600 (one
            hour).
    """

    average_usage_target: int | None | Unset = UNSET
    cooldown_period_seconds: int | None | Unset = UNSET
    custom_metrics: AutomaticScalingStrategyCustomMetrics | Unset = UNSET
    replicas_max: int | Unset = UNSET
    replicas_min: int | Unset = UNSET
    resource_type: AutomaticScalingStrategyResourceType | Unset = UNSET
    scale_down_stabilization_window_seconds: int | None | Unset = UNSET
    scale_up_stabilization_window_seconds: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        average_usage_target: int | None | Unset
        if isinstance(self.average_usage_target, Unset):
            average_usage_target = UNSET
        else:
            average_usage_target = self.average_usage_target

        cooldown_period_seconds: int | None | Unset
        if isinstance(self.cooldown_period_seconds, Unset):
            cooldown_period_seconds = UNSET
        else:
            cooldown_period_seconds = self.cooldown_period_seconds

        custom_metrics: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_metrics, Unset):
            custom_metrics = self.custom_metrics.to_dict()

        replicas_max = self.replicas_max

        replicas_min = self.replicas_min

        resource_type: str | Unset = UNSET
        if not isinstance(self.resource_type, Unset):
            resource_type = self.resource_type.value

        scale_down_stabilization_window_seconds: int | None | Unset
        if isinstance(self.scale_down_stabilization_window_seconds, Unset):
            scale_down_stabilization_window_seconds = UNSET
        else:
            scale_down_stabilization_window_seconds = (
                self.scale_down_stabilization_window_seconds
            )

        scale_up_stabilization_window_seconds: int | None | Unset
        if isinstance(self.scale_up_stabilization_window_seconds, Unset):
            scale_up_stabilization_window_seconds = UNSET
        else:
            scale_up_stabilization_window_seconds = (
                self.scale_up_stabilization_window_seconds
            )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if average_usage_target is not UNSET:
            field_dict["averageUsageTarget"] = average_usage_target
        if cooldown_period_seconds is not UNSET:
            field_dict["cooldownPeriodSeconds"] = cooldown_period_seconds
        if custom_metrics is not UNSET:
            field_dict["customMetrics"] = custom_metrics
        if replicas_max is not UNSET:
            field_dict["replicasMax"] = replicas_max
        if replicas_min is not UNSET:
            field_dict["replicasMin"] = replicas_min
        if resource_type is not UNSET:
            field_dict["resourceType"] = resource_type
        if scale_down_stabilization_window_seconds is not UNSET:
            field_dict["scaleDownStabilizationWindowSeconds"] = (
                scale_down_stabilization_window_seconds
            )
        if scale_up_stabilization_window_seconds is not UNSET:
            field_dict["scaleUpStabilizationWindowSeconds"] = (
                scale_up_stabilization_window_seconds
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.automatic_scaling_strategy_custom_metrics import (
            AutomaticScalingStrategyCustomMetrics,
        )

        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_average_usage_target(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        average_usage_target = _parse_average_usage_target(
            d.pop("averageUsageTarget", UNSET)
        )

        def _parse_cooldown_period_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cooldown_period_seconds = _parse_cooldown_period_seconds(
            d.pop("cooldownPeriodSeconds", UNSET)
        )

        _custom_metrics = d.pop("customMetrics", UNSET)
        custom_metrics: AutomaticScalingStrategyCustomMetrics | Unset
        if isinstance(_custom_metrics, Unset):
            custom_metrics = UNSET
        else:
            custom_metrics = AutomaticScalingStrategyCustomMetrics.from_dict(
                _custom_metrics
            )

        replicas_max = d.pop("replicasMax", UNSET)

        replicas_min = d.pop("replicasMin", UNSET)

        _resource_type = d.pop("resourceType", UNSET)
        resource_type: AutomaticScalingStrategyResourceType | Unset
        if isinstance(_resource_type, Unset):
            resource_type = UNSET
        else:
            resource_type = AutomaticScalingStrategyResourceType(_resource_type)

        def _parse_scale_down_stabilization_window_seconds(
            data: object,
        ) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        scale_down_stabilization_window_seconds = (
            _parse_scale_down_stabilization_window_seconds(
                d.pop("scaleDownStabilizationWindowSeconds", UNSET)
            )
        )

        def _parse_scale_up_stabilization_window_seconds(
            data: object,
        ) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        scale_up_stabilization_window_seconds = (
            _parse_scale_up_stabilization_window_seconds(
                d.pop("scaleUpStabilizationWindowSeconds", UNSET)
            )
        )

        automatic_scaling_strategy = cls(
            average_usage_target=average_usage_target,
            cooldown_period_seconds=cooldown_period_seconds,
            custom_metrics=custom_metrics,
            replicas_max=replicas_max,
            replicas_min=replicas_min,
            resource_type=resource_type,
            scale_down_stabilization_window_seconds=scale_down_stabilization_window_seconds,
            scale_up_stabilization_window_seconds=scale_up_stabilization_window_seconds,
        )

        automatic_scaling_strategy.additional_properties = d
        return automatic_scaling_strategy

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
