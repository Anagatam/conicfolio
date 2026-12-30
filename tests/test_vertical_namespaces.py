# Copyright 2026 Anagatam Technologies Private Limited
# SPDX-License-Identifier: Apache-2.0

"""Unit tests for all 12 ConicFolio industry vertical SDK resource namespaces."""

from __future__ import annotations

from typing import Any, Dict, List, Tuple

import conicfolio


class _DummyResponse:
    def __init__(self, payload: Dict[str, Any]):
        self._payload = payload

    def json(self) -> Dict[str, Any]:
        return self._payload


def test_all_industry_vertical_sdk_namespaces_route_cleanly(monkeypatch: Any) -> None:
    client = conicfolio.ConicFolioClient(api_key="cf_test_key", base_url="https://api.conicfolio.com")
    calls: List[Tuple[str, str, Dict[str, Any]]] = []

    def _fake_post(path: str, payload: Dict[str, Any], idempotency_key: Any = None) -> Dict[str, Any]:
        calls.append(("POST", path, payload))
        return {"status": "OPTIMAL_VERIFIED", "path": path}

    def _fake_req(method: str, url: str, **kwargs: Any) -> _DummyResponse:
        calls.append((method, url, kwargs))
        return _DummyResponse({"vertical_count": 12, "verticals": []})

    monkeypatch.setattr(client, "_post_portfolio_endpoint", _fake_post)
    monkeypatch.setattr(client, "_request", _fake_req)

    cat = client.verticals.catalog()
    assert cat["vertical_count"] == 12
    assert client.food.coldchain({"skus": []})["path"] == "/v1/food/coldchain:optimize"
    assert client.food.recipe_blend({"ingredients": []})["path"] == "/v1/food/recipe:blend"
    assert client.food.india_darkstore_mesh({})["path"] == "/v1/food/india:darkstore-mesh"
    assert client.routing.vrptw({"stops": []})["path"] == "/v1/routing/vrptw:optimize"
    assert client.routing.ev({"stops": []})["path"] == "/v1/routing/ev:optimize"
    assert client.grid.acopf({"bus_loads_mw": [50]})["path"] == "/v1/grid/acopf:dispatch"
    assert client.supply_chain.inventory({"holding_costs": [1]})["path"] == "/v1/supply-chain/inventory:optimize"
    assert client.packing.container_3d({"container_dims": [10, 10, 10], "items": []})["path"] == "/v1/packing/container-3d:solve"
    assert client.packing.cutting_stock({"sheet_width": 100, "sheet_height": 100, "pieces": []})["path"] == "/v1/packing/cutting-stock:solve"
    assert client.compute.gpu_packing({"pods": [], "nodes": []})["path"] == "/v1/compute/gpu-packing:solve"
    assert client.manufacturing.job_shop({"jobs": []})["path"] == "/v1/manufacturing/job-shop:schedule"
    assert client.pricing.markdown({"skus": []})["path"] == "/v1/pricing/markdown:optimize"
    assert client.pricing.media_mix({"channels": [], "total_budget": 1000})["path"] == "/v1/pricing/media-mix:optimize"
    assert client.scheduling.workforce({})["path"] == "/v1/scheduling/workforce:solve"
    assert client.scheduling.surgical_or({"surgeries": []})["path"] == "/v1/scheduling/surgical-or:solve"
    assert client.scheduling.transit({})["path"] == "/v1/scheduling/transit:solve"
    assert client.process.blending({"feeds": [], "target_demand": 100})["path"] == "/v1/process/blending:solve"
    assert client.networks.allocate("telecom", {"demands": [10]})["path"] == "/v1/networks/telecom:allocate"
    assert client.credit.optimize_book({"pd": [0.02]})["path"] == "/v1/credit:optimize_book"
    assert client.orbitsat.catalog()["vertical_count"] == 12
    assert client.orbitsat.constellation_tasking({"satellites": [], "targets": []})["path"] == "/v1/orbitsat:constellation_tasking"
    assert client.orbitsat.powered_descent({"initial_position_m": [0, 0, 1000], "initial_velocity_mps": [0, 0, -20]})["path"] == "/v1/orbitsat:powered_descent"
    assert client.orbitsat.conjunction_avoidance({"conjunctions": []})["path"] == "/v1/orbitsat:conjunction_avoidance"
    assert client.orbitsat.rf_satcom_beam({"beams": []})["path"] == "/v1/orbitsat:rf_satcom_beam"
    assert client.orbitsat.rendezvous_rpo({"initial_state_lvlh": [0, -500, 0, 0, 0, 0]})["path"] == "/v1/orbitsat:rendezvous_rpo"
    assert client.orbitsat.station_keeping({})["path"] == "/v1/orbitsat:station_keeping"
    assert client.orbitsat.oisl_routing({"num_nodes": 3, "links": [], "flows": []})["path"] == "/v1/orbitsat:oisl_routing"
    assert client.orbitsat.launch_rideshare({"launches": [], "payloads": []})["path"] == "/v1/orbitsat:launch_rideshare"
    assert client.orbitsat.walker_constellation({"regions": []})["path"] == "/v1/orbitsat:walker_constellation"
    assert client.orbitsat.orbital_transfer({})["path"] == "/v1/orbitsat:orbital_transfer"
    assert client.aerolink.catalog()["vertical_count"] == 12
    assert client.aerolink.fleet_readiness({"lrus": []})["path"] == "/v1/aerolink:fleet_readiness"
    assert client.aerolink.airlift_mission({"aircraft": [], "missions": []})["path"] == "/v1/aerolink:airlift_mission"
    assert client.aerolink.tanker_refueling({"tankers": [], "receivers": [], "tracks": []})["path"] == "/v1/aerolink:tanker_refueling"
    assert client.aerolink.tail_mro_recovery({"tails": [], "flights": []})["path"] == "/v1/aerolink:tail_mro_recovery"
    assert client.aerolink.atfm_ground_delay({"slot_capacities": [2], "flights": []})["path"] == "/v1/aerolink:atfm_ground_delay"
    assert client.aerolink.contrail_trajectory({"segments": []})["path"] == "/v1/aerolink:contrail_trajectory"
    assert client.aerolink.crew_pairing({"flights": [], "crew_bases": ["DEL"]})["path"] == "/v1/aerolink:crew_pairing"
    assert client.aerolink.utm_evtol_corridor({"flights": [], "corridors": []})["path"] == "/v1/aerolink:utm_evtol_corridor"
    assert client.aerolink.allocate_network("aviation", {"demands": [10]})["path"] == "/v1/networks/aviation:allocate"
    assert len(calls) == 41
