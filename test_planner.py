import unittest

from flask_backend import app, data_manager
from planning_algorithms_structured import generate_itinerary


def spot(name, area="A", fee=0, fare=200):
    return {"name": name, "area": area, "entry_fee": fee, "transport_cost": fare, "location_type": "x"}


class PlannerTest(unittest.TestCase):
    def test_budget_keeps_free_spots_only(self):
        plan = generate_itinerary([spot("free"), spot("paid", fee=500)], "budget", "Tokyo")
        self.assertEqual([s["name"] for s in plan["days"][0]["locations"]], ["free"])

    def test_large_area_is_split_across_days(self):
        plan = generate_itinerary([spot(str(i)) for i in range(7)], "balanced", "Tokyo")
        self.assertEqual([len(d["locations"]) for d in plan["days"]], [5, 2])

    def test_day_pass_caps_transport(self):
        plan = generate_itinerary([spot("far", fare=5000)], "balanced", "Tokyo")
        self.assertEqual(plan["totalTransportFee"], 1600)

    def test_last_night_is_not_charged(self):
        plan = generate_itinerary([spot("a", "A"), spot("b", "B")], "balanced", "Tokyo")
        self.assertEqual(plan["totalAccommodationCost"], 10000)

    def test_total_is_the_sum_of_its_parts(self):
        plan = generate_itinerary([spot("a", "A", 300), spot("b", "B")], "luxury", "Kyoto")
        parts = ("totalEntryFee", "totalTransportFee", "totalFoodCost", "totalAccommodationCost")
        self.assertEqual(plan["totalCost"], sum(plan[p] for p in parts))

    def test_every_city_returns_a_plan_through_the_api(self):
        client = app.test_client()
        for city in data_manager.get_cities():
            anime = [a["anime_name"] for a in data_manager.get_anime_by_city(city)]
            reply = client.post("/api/generate-itinerary", json={"city": city, "anime": anime, "style": "balanced"})
            self.assertTrue(reply.get_json()["itinerary"]["hasContent"], city)


if __name__ == "__main__":
    unittest.main()
