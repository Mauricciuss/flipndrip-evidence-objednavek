from app import main
app = main.app
print('routes:')
for route in app.routes:
    print(route.path, type(route).__name__, getattr(route, 'name', None))
