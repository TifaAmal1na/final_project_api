import allure

from data.data import AIRPORT_DATA


@allure.feature("Airport")
@allure.story("Calculate Airport Distance")
@allure.title("Positive - Calculate airport distance")
def test_airport_distance_success(public_client):

    payload = {
        "from": AIRPORT_DATA["from_airport"],
        "to": AIRPORT_DATA["to_airport"]
    }

    response = public_client.calculate_distance(payload)
    
    print("\n[POSITIVE TEST - CALCULATE AIRPORT DISTANCE]")
    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    allure.attach(
        response.text,
        name="Success Response",
        attachment_type=allure.attachment_type.JSON
    )

    assert response.status_code == 200
    assert "data" in response.json()


@allure.feature("Airport")
@allure.story("Calculate Airport Distance")
@allure.title("Negative - Missing airport parameters")
def test_airport_distance_missing_parameter(public_client):

    response = public_client.calculate_distance({})
    
    print("\n[NEGATIVE TEST - MISSING AIRPORT PARAMETERS]")
    print("\nStatus Code:", response.status_code)
    print("Response Body:", response.text)

    allure.attach(
        response.text,
        name="Negative Response",
        attachment_type=allure.attachment_type.JSON
    )

    assert response.status_code == 422