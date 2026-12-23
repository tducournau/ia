def test_get_activities_returns_all_activities(client):
    # Arrange
    expected_activity = "Chess Club"

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert expected_activity in data
    assert "michael@mergington.edu" in data[expected_activity]["participants"]


def test_get_activities_has_expected_fields(client):
    # Arrange
    expected_keys = {"description", "schedule", "max_participants", "participants"}

    # Act
    response = client.get("/activities")

    # Assert
    for details in response.json().values():
        assert set(details.keys()) == expected_keys
        assert isinstance(details["participants"], list)
