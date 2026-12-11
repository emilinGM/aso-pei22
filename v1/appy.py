VERSION = os.environ.get("APP_VERSION", "v1")
REVISION = os.environ.get("K_REVISION", "local")
INSTANCIA = uuid.uuid4().hex[:6]
redis_host = os.environ.get("REDIS_HOST")
# si hay redis_host: r = redis.Redis(...)

@app.get("/")
def index():
    global contador
    if r:
        n = r.incr("visitas")
    else:
        contador += 1
        n = contador
    return f"{VERSION} · visitas={n} · ..."
