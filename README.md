# Django Freelance Marketplace (FreelaHub)

A complete marketplace starter built with Django following your blueprint:

- Multi-role users (freelancer, client, or both)
- Service listings with category/subcategory/tags/price/delivery
- Custom project requests + proposals
- Order lifecycle + milestones + deliverables
- Escrow transaction model with configurable commission fee
- Messaging + notifications
- Reviews and freelancer reputation
- User dashboard and admin analytics
- Monetization plan page

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Main apps

- `accounts`: custom user model and freelancer profile
- `marketplace`: services, categories, projects, proposals, reviews
- `orders`: orders, milestones, deliverables
- `payments`: escrow and withdrawals
- `communication`: chat conversations, messages, notifications
- `dashboard`: user dashboard and admin analytics

## Notes

- SQLite is the default database for local development.
- For production, use PostgreSQL and move secret key + payment credentials to environment variables.
- Payment gateways (Stripe/PayPal/Telebirr) are modeled in data structures and ready for integration service classes.
