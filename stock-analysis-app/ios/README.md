# iOS App

The iOS client will be built with SwiftUI. This starter reserves the frontend workspace while the API contract is established.

## Planned integration

The app will use `URLSession` and `Codable` models to request:

```text
GET http://127.0.0.1:8000/companies/{symbol}
```

When running in the iOS Simulator, `127.0.0.1` reaches the Mac-hosted backend. A physical device will need the Mac's local network address and appropriate App Transport Security/local network configuration.

The first SwiftUI screen will provide company selection, loading and error states, and a financial summary card for the API response.
