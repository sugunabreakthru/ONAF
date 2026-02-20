# AgriONDC — URL & Pages Reference

## Web UI Pages

| URL | Page | Who Can Access | Purpose |
|-----|------|----------------|---------|
| `/` | Home / Landing | Everyone | Platform introduction, features, pitch, stats |
| `/auth/register/` | Register | New users | Sign up as Farmer or Buyer, redirects to Dashboard |
| `/auth/login/` | Login | New users | Phone + password authentication |
| `/auth/logout/` | Logout | Logged-in users | Ends session and redirects to Home |
| `/dashboard/` | Dashboard | Logged-in users | Overview: order stats, recent orders, sidebar navigation |
| `/products/` | Marketplace Catalog | Everyone | Browse all listed produce, search by name, connect farmer |
| `/products/add/` | Add Product | Farmers only | Form to list new yield (title, price, unit, stock) |
| `/products/mine/` | My Listings | Farmers only | View and delete your own product listings |
| `/products/<id>/delete/` | Delete Product | Farmer (owner) | POST endpoint to delete a specific product listing |
| `/orders/` | My Orders | Logged-in users | Table of all past orders with status badges |
| `/orders/place/` | Place Order | Logged-in users | POST endpoint triggered from Marketplace to create an order |
| `/schemes/` | Government Schemes | Everyone | Browse all available agri subsidy schemes |
| `/schemes/check/` | Eligibility Check | Everyone | POST form — enter crop + land size to find matching schemes |

---

## REST API Endpoints

### Authentication (JWT)
| Method | URL | Purpose |
|--------|-----|---------|
| POST | `/api/v1/auth/register/` | Register a new user, returns user data |
| POST | `/api/v1/auth/token/` | Login — returns `access` + `refresh` JWT tokens |
| POST | `/api/v1/auth/token/refresh/` | Refresh an expired access token |

### Farmers
| Method | URL | Purpose |
|--------|-----|---------|
| GET | `/api/v1/farmers/profiles/` | List all farmer profiles |
| POST | `/api/v1/farmers/profiles/` | Create your farmer profile |
| GET | `/api/v1/farmers/profiles/<id>/` | Retrieve a specific farmer profile |

### Products & Inventory
| Method | URL | Purpose |
|--------|-----|---------|
| GET | `/api/v1/products/catalog/` | List all products (supports `?search=` filter) |
| POST | `/api/v1/products/catalog/` | Create a new product listing |
| GET | `/api/v1/products/catalog/<id>/` | Get a single product detail |
| PATCH | `/api/v1/products/catalog/<id>/` | Update a product |
| DELETE | `/api/v1/products/catalog/<id>/` | Delete a product |

### Orders
| Method | URL | Purpose |
|--------|-----|---------|
| GET | `/api/v1/orders/` | List all orders belonging to the current buyer |
| POST | `/api/v1/orders/` | Create an order (body: `{items: [{product_id, quantity}]}`) |
| GET | `/api/v1/orders/<id>/` | Get details for a specific order |

### Payments
| Method | URL | Purpose |
|--------|-----|---------|
| GET | `/api/v1/payments/` | List payments for your orders |
| POST | `/api/v1/payments/verify/` | Verify Razorpay signature after checkout |

### Government Schemes
| Method | URL | Purpose |
|--------|-----|---------|
| GET | `/api/v1/schemes/registry/` | List all registered government schemes |
| POST | `/api/v1/schemes/registry/check-eligibility/` | Check scheme eligibility for given crop + land_size |

---

## Developer Tools

| URL | Purpose |
|-----|---------|
| `/admin/` | Django Admin panel — manage all data |
| `/api/schema/swagger-ui/` | Interactive Swagger API documentation UI |
| `/api/schema/redoc/` | ReDoc-style readable API documentation |
| `/api/schema/` | Raw OpenAPI 3.0 JSON schema |
