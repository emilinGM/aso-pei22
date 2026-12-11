import os
from flask import Flask, jsonify

app = Flask(__name__)

redis_host = os.environ.get("REDIS_HOST")
r = None
if redis_host:
    import redis
    r = redis.Redis(host=redis_host, port=int(os.environ.get("REDIS_PORT", 6379)))

contador_visitas = 0

@app.route("/", methods=["GET"])
def index():
    global contador_visitas
    if r:
        n = r.incr("visitas")
    else:
        contador_visitas += 1
        n = contador_visitas

    return (
        jsonify(
            {
                "status": "ok",
                "visits": n,
                "author": os.environ.get("_AUTHOR", "Desconocido"),
            }
        ),
        200,
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
