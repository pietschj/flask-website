from app import create_app

app = create_app()

if __name__ == "__main__":
    # listen on all interfaces so other devices on the LAN can reach it
    app.run(host="0.0.0.0", port=5000, debug=True)