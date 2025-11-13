from locust import HttpUser, task

class User(HttpUser):
    @task
    def test_index(self):
        self.client.get("/")
    
    @task
    def test_clubs(self):
        self.client.get("/clubs-list")
    
    @task
    def test_login(self):
        self.client.post("/showSummary", data={"email": "john@simplylift.co"})

    @task
    def test_purchase(self):
        with self.client.post("/purchasePlaces", 
                             data={
                                 "competition": "Spring Festival",
                                 "club": "Simply Lift",
                                 "places": "2"
                             },
                             catch_response=True) as response:
            if response.elapsed.total_seconds() > 2:
                response.failure(f"Mise à jour trop lente: {response.elapsed.total_seconds():.2f}s")
            else:
                response.success()
