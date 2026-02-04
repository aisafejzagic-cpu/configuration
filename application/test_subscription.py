from app import create_app, db
from app.business.services.subscription_service import SubscriptionService
from app.data.repositories.subscriber_repository import SubscriberRepository
from app.data.models.subscriber import Subscriber

app = create_app()

with app.app_context():
    # Clear existing data
    Subscriber.query.delete()
    db.session.commit()
    
    # Test the complete service flow
    repo = SubscriberRepository()
    service = SubscriptionService(repo)
    
    print("Test 1: Valid subscription")
    success, error = service.subscribe("john@example.com", "John Smith")
    print(f"  Result: success={success}, error='{error}'")
    
    print("\nTest 2: Duplicate email")
    success, error = service.subscribe("john@example.com", "Another John")
    print(f"  Result: success={success}, error='{error}'")
    
    print("\nTest 3: Invalid email format")
    success, error = service.subscribe("invalid-email", "Test")
    print(f"  Result: success={success}, error='{error}'")
    
    print("\nTest 4: Email normalization (uppercase + spaces)")
    success, error = service.subscribe("  JANE@EXAMPLE.COM  ", "  Jane Doe  ")
    print(f"  Result: success={success}, error='{error}'")
    
    print("\nDatabase contents:")
    subscribers = Subscriber.query.all()
    for sub in subscribers:
        print(f"  - {sub.email} ({sub.name})")
