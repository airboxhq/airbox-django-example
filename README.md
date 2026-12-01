# Airbox Django example

Send a WhatsApp message with [Airbox](https://github.com/airboxhq) from a Django view: one call to the Airbox API, which sends WhatsApp and Instagram messages through one REST API.

## Run it

1. Get a test key: sign up at https://crm.fintelligence.kz/register/integrator. A test key sends to a simulator, so nothing reaches a real phone.
2. Put it in the environment:

   ```bash
   export WHATSAPP_API_KEY=your-test-key
   ```

3. Install and start the server:

   ```bash
   python3 -m venv .venv && . .venv/bin/activate
   pip install -r requirements.txt
   python manage.py runserver
   ```

Then send a message:

```bash
curl http://127.0.0.1:8000/send-text
```

## License

MIT
