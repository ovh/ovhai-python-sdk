from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="Probe")


@_attrs_define
class Probe:
    """
    Attributes:
        failure_threshold (int | None | Unset): Minimum consecutive failures for the probe to be considered failed after
            having succeeded. Defaults to 3. Minimum value is 1.
        initial_delay_seconds (int | None | Unset): Number of seconds after the container has started before liveness
            probes are initiated.
        path (None | str | Unset): Path to access (defaults to /)
        period_seconds (int | None | Unset): How often (in seconds) to perform the probe. Default to 10 seconds. Minimum
            value is 1.
        port (int | None | Unset): Number of the port to access (defaults to app.DefaultHTTPPort)
        success_threshold (int | None | Unset): Minimum consecutive successes for the probe to be considered successful
            after having failed. Defaults to 1. Must be 1 for liveness and startup. Minimum value is 1.
        termination_grace_period_seconds (int | None | Unset): Optional duration in seconds the pod needs to terminate
            gracefully upon probe failure. The grace period is the duration in seconds after the processes running in the
            pod are sent a termination signal and the time when the processes are forcibly halted with a kill signal. Set
            this value longer than the expected cleanup time for your process. If this value is nil, the pod's
            terminationGracePeriodSeconds will be used. Otherwise, this value overrides the value provided by the pod spec.
            Value must be non-negative integer. The value zero indicates stop immediately via the kill signal (no
            opportunity to shut down). This is a beta field and requires enabling ProbeTerminationGracePeriod feature gate.
            Minimum value is 1. spec.terminationGracePeriodSeconds is used if unset.
        timeout_seconds (int | None | Unset): Number of seconds after which the probe times out. Defaults to 1 second.
            Minimum value is 1.
    """

    failure_threshold: int | None | Unset = UNSET
    initial_delay_seconds: int | None | Unset = UNSET
    path: None | str | Unset = UNSET
    period_seconds: int | None | Unset = UNSET
    port: int | None | Unset = UNSET
    success_threshold: int | None | Unset = UNSET
    termination_grace_period_seconds: int | None | Unset = UNSET
    timeout_seconds: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        failure_threshold: int | None | Unset
        if isinstance(self.failure_threshold, Unset):
            failure_threshold = UNSET
        else:
            failure_threshold = self.failure_threshold

        initial_delay_seconds: int | None | Unset
        if isinstance(self.initial_delay_seconds, Unset):
            initial_delay_seconds = UNSET
        else:
            initial_delay_seconds = self.initial_delay_seconds

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        period_seconds: int | None | Unset
        if isinstance(self.period_seconds, Unset):
            period_seconds = UNSET
        else:
            period_seconds = self.period_seconds

        port: int | None | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        success_threshold: int | None | Unset
        if isinstance(self.success_threshold, Unset):
            success_threshold = UNSET
        else:
            success_threshold = self.success_threshold

        termination_grace_period_seconds: int | None | Unset
        if isinstance(self.termination_grace_period_seconds, Unset):
            termination_grace_period_seconds = UNSET
        else:
            termination_grace_period_seconds = self.termination_grace_period_seconds

        timeout_seconds: int | None | Unset
        if isinstance(self.timeout_seconds, Unset):
            timeout_seconds = UNSET
        else:
            timeout_seconds = self.timeout_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if failure_threshold is not UNSET:
            field_dict["failureThreshold"] = failure_threshold
        if initial_delay_seconds is not UNSET:
            field_dict["initialDelaySeconds"] = initial_delay_seconds
        if path is not UNSET:
            field_dict["path"] = path
        if period_seconds is not UNSET:
            field_dict["periodSeconds"] = period_seconds
        if port is not UNSET:
            field_dict["port"] = port
        if success_threshold is not UNSET:
            field_dict["successThreshold"] = success_threshold
        if termination_grace_period_seconds is not UNSET:
            field_dict["terminationGracePeriodSeconds"] = (
                termination_grace_period_seconds
            )
        if timeout_seconds is not UNSET:
            field_dict["timeoutSeconds"] = timeout_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_failure_threshold(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        failure_threshold = _parse_failure_threshold(d.pop("failureThreshold", UNSET))

        def _parse_initial_delay_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        initial_delay_seconds = _parse_initial_delay_seconds(
            d.pop("initialDelaySeconds", UNSET)
        )

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        def _parse_period_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        period_seconds = _parse_period_seconds(d.pop("periodSeconds", UNSET))

        def _parse_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_success_threshold(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        success_threshold = _parse_success_threshold(d.pop("successThreshold", UNSET))

        def _parse_termination_grace_period_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        termination_grace_period_seconds = _parse_termination_grace_period_seconds(
            d.pop("terminationGracePeriodSeconds", UNSET)
        )

        def _parse_timeout_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timeout_seconds = _parse_timeout_seconds(d.pop("timeoutSeconds", UNSET))

        probe = cls(
            failure_threshold=failure_threshold,
            initial_delay_seconds=initial_delay_seconds,
            path=path,
            period_seconds=period_seconds,
            port=port,
            success_threshold=success_threshold,
            termination_grace_period_seconds=termination_grace_period_seconds,
            timeout_seconds=timeout_seconds,
        )

        probe.additional_properties = d
        return probe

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
