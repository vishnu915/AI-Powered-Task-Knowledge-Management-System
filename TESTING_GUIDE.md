# Testing Guide

## Manual Testing Checklist

### Authentication Tests

#### Test 1: Admin Login
- [ ] Navigate to http://localhost:3000
- [ ] Enter email: admin@example.com
- [ ] Enter password: admin123
- [ ] Click Login
- [ ] **Expected**: Redirected to dashboard, see "Admin User" in navbar

#### Test 2: User Login
- [ ] Logout if logged in
- [ ] Enter email: user@example.com
- [ ] Enter password: user123
- [ ] Click Login
- [ ] **Expected**: Redirected to dashboard, see "Regular User" in navbar

#### Test 3: Invalid Login
- [ ] Enter email: wrong@example.com
- [ ] Enter password: wrongpass
- [ ] Click Login
- [ ] **Expected**: Error message "Incorrect email or password"

#### Test 4: Token Persistence
- [ ] Login successfully
- [ ] Refresh page (F5)
- [ ] **Expected**: Still logged in, not redirected to login page

#### Test 5: Logout
- [ ] Click Logout button
- [ ] **Expected**: Redirected to login page, token cleared

### Task Management Tests (Admin)

#### Test 6: Create Task
- [ ] Login as admin
- [ ] Navigate to Tasks page
- [ ] Click "Create Task"
- [ ] Enter title: "Test Task 1"
- [ ] Enter description: "This is a test task"
- [ ] Enter assigned_to: 2 (user ID)
- [ ] Click Create
- [ ] **Expected**: Task appears in list with "pending" status

#### Test 7: View All Tasks
- [ ] Login as admin
- [ ] Navigate to Tasks page
- [ ] **Expected**: See all tasks in system

#### Test 8: Filter Tasks by Status
- [ ] Navigate to Tasks page
- [ ] Select "Completed" from filter dropdown
- [ ] **Expected**: Only completed tasks shown

#### Test 9: Update Task Status
- [ ] Navigate to Tasks page
- [ ] Find a pending task
- [ ] Change status dropdown to "In Progress"
- [ ] **Expected**: Task status updates, page refreshes

#### Test 10: Delete Task
- [ ] Login as admin
- [ ] Create a test task
- [ ] Note: Delete functionality should be added if needed
- [ ] **Expected**: Task removed from list

### Task Management Tests (User)

#### Test 11: View Assigned Tasks Only
- [ ] Login as user
- [ ] Navigate to Tasks page
- [ ] **Expected**: Only see tasks assigned to this user

#### Test 12: Update Own Task Status
- [ ] Login as user
- [ ] Navigate to Tasks page
- [ ] Change status of assigned task
- [ ] **Expected**: Status updates successfully

#### Test 13: Cannot Create Tasks
- [ ] Login as user
- [ ] Navigate to Tasks page
- [ ] **Expected**: No "Create Task" button visible

### Document Management Tests (Admin)

#### Test 14: Upload Document
- [ ] Login as admin
- [ ] Navigate to Documents page
- [ ] Click file input
- [ ] Select a .txt file from sample_documents/
- [ ] Click Upload
- [ ] **Expected**: Document appears in list, success message shown

#### Test 15: View Document List
- [ ] Navigate to Documents page
- [ ] **Expected**: See all uploaded documents with metadata

#### Test 16: View Document Content
- [ ] Click on a document
- [ ] **Expected**: See document content preview

#### Test 17: Delete Document
- [ ] Login as admin
- [ ] Navigate to Documents page
- [ ] Click Delete on a document
- [ ] Confirm deletion
- [ ] **Expected**: Document removed from list

#### Test 18: Upload Invalid File Type
- [ ] Try to upload a .pdf or .docx file
- [ ] **Expected**: Error message "Only .txt files are supported"

### Document Management Tests (User)

#### Test 19: View Documents (User)
- [ ] Login as user
- [ ] Navigate to Documents page
- [ ] **Expected**: Can view documents but no upload/delete buttons

### AI Search Tests

#### Test 20: Basic Search
- [ ] Ensure documents are uploaded
- [ ] Navigate to Search page
- [ ] Enter query: "machine learning"
- [ ] Click Search
- [ ] **Expected**: Relevant documents returned with scores

#### Test 21: Semantic Search
- [ ] Enter query: "neural networks"
- [ ] Click Search
- [ ] **Expected**: Returns ML document even if exact phrase not present

#### Test 22: Empty Search
- [ ] Leave search box empty
- [ ] Click Search
- [ ] **Expected**: No results or validation message

#### Test 23: No Results
- [ ] Enter query: "quantum physics" (if no such document)
- [ ] Click Search
- [ ] **Expected**: "No results found" message

#### Test 24: Multiple Results
- [ ] Enter query: "python"
- [ ] Click Search
- [ ] **Expected**: Multiple relevant documents ranked by score

### Analytics Tests

#### Test 25: View Analytics (Admin)
- [ ] Login as admin
- [ ] Navigate to Analytics page
- [ ] **Expected**: See all statistics:
  - Total tasks
  - Completed/pending/in progress counts
  - Completion rate
  - Top searches
  - Recent activity

#### Test 26: View Analytics (User)
- [ ] Login as user
- [ ] Navigate to Analytics page
- [ ] **Expected**: See personal task stats and system-wide analytics

#### Test 27: Activity Logging
- [ ] Perform various actions (login, create task, search)
- [ ] Navigate to Analytics page
- [ ] **Expected**: See recent activities logged

#### Test 28: Search Statistics
- [ ] Perform multiple searches
- [ ] Navigate to Analytics page
- [ ] **Expected**: See search queries in "Top Searches"

### Dashboard Tests

#### Test 29: Dashboard Overview
- [ ] Login and view dashboard
- [ ] **Expected**: See:
  - Welcome message with user name
  - Task statistics cards
  - Recent tasks list

#### Test 30: Dashboard Stats Accuracy
- [ ] Note task counts on dashboard
- [ ] Navigate to Tasks page
- [ ] Count tasks manually
- [ ] **Expected**: Numbers match

### Navigation Tests

#### Test 31: Navbar Links
- [ ] Click each navbar link
- [ ] **Expected**: Navigate to correct page

#### Test 32: Protected Routes
- [ ] Logout
- [ ] Try to access http://localhost:3000/tasks directly
- [ ] **Expected**: Redirected to login page

#### Test 33: Role-Based Navigation
- [ ] Login as user
- [ ] **Expected**: All menu items visible but some features restricted

### API Tests (Using Swagger UI)

#### Test 34: API Documentation
- [ ] Navigate to http://localhost:8000/docs
- [ ] **Expected**: See interactive API documentation

#### Test 35: Test Login Endpoint
- [ ] Open /auth/login endpoint
- [ ] Click "Try it out"
- [ ] Enter credentials
- [ ] Execute
- [ ] **Expected**: 200 response with token

#### Test 36: Test Protected Endpoint
- [ ] Try /tasks endpoint without authentication
- [ ] **Expected**: 401 Unauthorized

#### Test 37: Test with Authentication
- [ ] Click "Authorize" button
- [ ] Enter: Bearer {your_token}
- [ ] Try /tasks endpoint
- [ ] **Expected**: 200 response with tasks

### Performance Tests

#### Test 38: Page Load Time
- [ ] Clear browser cache
- [ ] Navigate to application
- [ ] **Expected**: Initial load < 3 seconds

#### Test 39: Search Response Time
- [ ] Perform search query
- [ ] **Expected**: Results appear < 1 second

#### Test 40: Large Document Upload
- [ ] Create a large .txt file (1MB+)
- [ ] Upload as admin
- [ ] **Expected**: Upload completes successfully

### Error Handling Tests

#### Test 41: Network Error
- [ ] Stop backend server
- [ ] Try to perform any action
- [ ] **Expected**: Appropriate error message

#### Test 42: Invalid Token
- [ ] Manually edit token in localStorage
- [ ] Refresh page
- [ ] **Expected**: Redirected to login

#### Test 43: Database Error
- [ ] Stop MySQL server
- [ ] Try to access application
- [ ] **Expected**: Backend shows database error

### Browser Compatibility Tests

#### Test 44: Chrome
- [ ] Test all features in Chrome
- [ ] **Expected**: Everything works

#### Test 45: Firefox
- [ ] Test all features in Firefox
- [ ] **Expected**: Everything works

#### Test 46: Edge
- [ ] Test all features in Edge
- [ ] **Expected**: Everything works

#### Test 47: Mobile Responsive
- [ ] Open in mobile view (F12 → Toggle device toolbar)
- [ ] **Expected**: UI adapts to mobile screen

## Automated Testing

### Backend Unit Tests

Create `backend/tests/test_auth.py`:
```python
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login_success():
    response = client.post(
        "/auth/login",
        json={"email": "admin@example.com", "password": "admin123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_invalid():
    response = client.post(
        "/auth/login",
        json={"email": "wrong@example.com", "password": "wrong"}
    )
    assert response.status_code == 401

def test_protected_endpoint_without_auth():
    response = client.get("/tasks")
    assert response.status_code == 401
```

Create `backend/tests/test_tasks.py`:
```python
def test_create_task_as_admin(admin_token):
    response = client.post(
        "/tasks",
        json={
            "title": "Test Task",
            "description": "Test Description",
            "assigned_to": 2
        },
        headers={"Authorization": f"Bearer {admin_token}"}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Test Task"

def test_create_task_as_user(user_token):
    response = client.post(
        "/tasks",
        json={
            "title": "Test Task",
            "description": "Test Description",
            "assigned_to": 2
        },
        headers={"Authorization": f"Bearer {user_token}"}
    )
    assert response.status_code == 403
```

### Run Backend Tests
```bash
cd backend
pip install pytest pytest-cov
pytest tests/ -v
pytest tests/ --cov=app
```

### Frontend Unit Tests

Create `frontend/src/components/__tests__/Login.test.js`:
```javascript
import { render, screen, fireEvent } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import Login from '../Login';
import { AuthProvider } from '../../context/AuthContext';

test('renders login form', () => {
  render(
    <BrowserRouter>
      <AuthProvider>
        <Login />
      </AuthProvider>
    </BrowserRouter>
  );
  
  expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/password/i)).toBeInTheDocument();
  expect(screen.getByRole('button', { name: /login/i })).toBeInTheDocument();
});

test('shows error on invalid login', async () => {
  // Mock API call
  // Test error display
});
```

### Run Frontend Tests
```bash
cd frontend
npm test
```

### Integration Tests

Create `backend/tests/test_integration.py`:
```python
def test_full_workflow():
    # Login
    login_response = client.post("/auth/login", json={
        "email": "admin@example.com",
        "password": "admin123"
    })
    token = login_response.json()["access_token"]
    
    # Create task
    task_response = client.post(
        "/tasks",
        json={"title": "Integration Test", "assigned_to": 2},
        headers={"Authorization": f"Bearer {token}"}
    )
    task_id = task_response.json()["id"]
    
    # Update task
    update_response = client.put(
        f"/tasks/{task_id}",
        json={"status": "completed"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert update_response.json()["status"] == "completed"
    
    # Verify in analytics
    analytics_response = client.get(
        "/analytics",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert analytics_response.json()["tasks"]["completed"] > 0
```

### Load Testing

Create `load_test.py`:
```python
from locust import HttpUser, task, between

class TaskUser(HttpUser):
    wait_time = between(1, 3)
    
    def on_start(self):
        # Login
        response = self.client.post("/auth/login", json={
            "email": "user@example.com",
            "password": "user123"
        })
        self.token = response.json()["access_token"]
    
    @task(3)
    def get_tasks(self):
        self.client.get(
            "/tasks",
            headers={"Authorization": f"Bearer {self.token}"}
        )
    
    @task(1)
    def search(self):
        self.client.post(
            "/search",
            json={"query": "machine learning", "top_k": 5},
            headers={"Authorization": f"Bearer {self.token}"}
        )
```

Run load test:
```bash
pip install locust
locust -f load_test.py --host=http://localhost:8000
# Open http://localhost:8089
```

## Test Data Setup

### Create Test Users
```python
# backend/tests/conftest.py
import pytest
from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

@pytest.fixture
def test_db():
    db = SessionLocal()
    yield db
    db.close()

@pytest.fixture
def test_user(test_db):
    user = User(
        email="test@example.com",
        hashed_password=get_password_hash("testpass"),
        full_name="Test User",
        role_id=2
    )
    test_db.add(user)
    test_db.commit()
    return user
```

### Create Test Documents
```bash
# Create test documents
echo "Test document content for testing search functionality" > test_doc.txt
```

## Continuous Integration

### GitHub Actions Workflow

Create `.github/workflows/test.yml`:
```yaml
name: Tests

on: [push, pull_request]

jobs:
  backend-tests:
    runs-on: ubuntu-latest
    
    services:
      mysql:
        image: mysql:8.0
        env:
          MYSQL_ROOT_PASSWORD: root
          MYSQL_DATABASE: test_db
        ports:
          - 3306:3306
    
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
          pip install pytest pytest-cov
      
      - name: Run tests
        run: |
          cd backend
          pytest tests/ --cov=app
  
  frontend-tests:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Node
        uses: actions/setup-node@v2
        with:
          node-version: 16
      
      - name: Install dependencies
        run: |
          cd frontend
          npm install
      
      - name: Run tests
        run: |
          cd frontend
          npm test -- --coverage
```

## Test Coverage Goals

- Backend: > 80% code coverage
- Frontend: > 70% code coverage
- Critical paths: 100% coverage
- API endpoints: 100% coverage

## Bug Reporting Template

```markdown
**Bug Description**
Clear description of the bug

**Steps to Reproduce**
1. Go to '...'
2. Click on '...'
3. See error

**Expected Behavior**
What should happen

**Actual Behavior**
What actually happens

**Screenshots**
If applicable

**Environment**
- OS: [e.g., Windows 10]
- Browser: [e.g., Chrome 96]
- Version: [e.g., 1.0.0]

**Additional Context**
Any other relevant information
```

## Testing Best Practices

1. **Test Early and Often**: Don't wait until the end
2. **Automate Where Possible**: Reduce manual testing
3. **Test Edge Cases**: Not just happy paths
4. **Use Realistic Data**: Test with production-like data
5. **Test Security**: Always test authentication and authorization
6. **Performance Testing**: Test under load
7. **Cross-browser Testing**: Test on multiple browsers
8. **Mobile Testing**: Test responsive design
9. **Document Tests**: Keep testing documentation updated
10. **Regression Testing**: Re-test after changes
