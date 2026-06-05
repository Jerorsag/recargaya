import random
from locust import HttpUser, task, between


class RecargaYaUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def recarga_normal(self):
        monto = random.choice([1000, 5000, 9999, 10000, 20000, 29999, 30000, 50000])
        self.client.post("/recarga", json={"monto": monto, "premium": False})

    @task(2)
    def recarga_premium(self):
        monto = random.choice([10000, 20000, 30000, 50000])
        self.client.post("/recarga", json={"monto": monto, "premium": True})

    @task(1)
    def health_check(self):
        self.client.get("/health")
