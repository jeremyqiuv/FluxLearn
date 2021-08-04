from src.logbook import MissionLog
from src.mission_data import MISSION_CLUSTERS
from src.mission_generator import build_mission


def test_build_mission_has_all_slices() -> None:
    mission = build_mission()
    assert set(mission.keys()) == set(MISSION_CLUSTERS.keys())


def test_logbook_records_last_note() -> None:
    log = MissionLog()
    mission_data = build_mission()
    record = log.log(mission_data, note="test run")
    assert "test run" in record.note
