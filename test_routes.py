try:
    from app import create_app
    app = create_app()
    print("App created successfully")
    with app.test_client() as client:
        resp = client.get('/')
        print(f"Login page status: {resp.status_code}")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
