#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for Recruitment CRM
Tests all CRUD operations for companies, contacts, jobs, candidates, activities
"""

import requests
import json
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get base URL from environment
BASE_URL = os.getenv('REACT_APP_BACKEND_URL', 'https://file-viewer-1.preview.emergentagent.com')
API_BASE = f"{BASE_URL}/api"

print(f"Testing API at: {API_BASE}")

# Test data storage
test_data = {
    'companies': [],
    'contacts': [],
    'jobs': [],
    'candidates': [],
    'activities': []
}

def test_api_endpoint(method, endpoint, data=None, expected_status=200):
    """Helper function to test API endpoints"""
    url = f"{API_BASE}{endpoint}"
    
    try:
        if method == 'GET':
            response = requests.get(url)
        elif method == 'POST':
            response = requests.post(url, json=data)
        elif method == 'PUT':
            response = requests.put(url, json=data)
        elif method == 'DELETE':
            response = requests.delete(url)
        
        print(f"{method} {endpoint} - Status: {response.status_code}")
        
        if response.status_code != expected_status:
            print(f"  ❌ Expected {expected_status}, got {response.status_code}")
            print(f"  Response: {response.text}")
            return None
        
        if response.status_code == 200 or response.status_code == 201:
            try:
                return response.json()
            except:
                return response.text
        
        return response.text
        
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        return None

def test_company_crud():
    """Test Company CRUD operations"""
    print("\n=== Testing Company CRUD Operations ===")
    
    # Test 1: Create companies
    companies_data = [
        {
            "name": "TechCorp Solutions",
            "industry": "Technology",
            "size": "500-1000",
            "location": "San Francisco, CA",
            "website": "https://techcorp.com",
            "description": "Leading software development company specializing in AI and machine learning solutions",
            "status": "active"
        },
        {
            "name": "Global Finance Inc",
            "industry": "Financial Services",
            "size": "1000+",
            "location": "New York, NY",
            "website": "https://globalfinance.com",
            "description": "International financial services provider with focus on investment banking",
            "status": "active"
        },
        {
            "name": "StartupX",
            "industry": "E-commerce",
            "size": "10-50",
            "location": "Austin, TX",
            "website": "https://startupx.com",
            "description": "Innovative e-commerce platform for sustainable products",
            "status": "prospect"
        }
    ]
    
    print("Creating companies...")
    for company_data in companies_data:
        result = test_api_endpoint('POST', '/companies', company_data)
        if result:
            test_data['companies'].append(result)
            print(f"  ✅ Created company: {result['name']} (ID: {result['id']})")
        else:
            print(f"  ❌ Failed to create company: {company_data['name']}")
    
    # Test 2: Get all companies
    print("\nRetrieving all companies...")
    companies = test_api_endpoint('GET', '/companies')
    if companies:
        print(f"  ✅ Retrieved {len(companies)} companies")
    else:
        print("  ❌ Failed to retrieve companies")
    
    # Test 3: Get specific company
    if test_data['companies']:
        company_id = test_data['companies'][0]['id']
        print(f"\nRetrieving company by ID: {company_id}")
        company = test_api_endpoint('GET', f'/companies/{company_id}')
        if company:
            print(f"  ✅ Retrieved company: {company['name']}")
        else:
            print("  ❌ Failed to retrieve company by ID")
    
    # Test 4: Update company
    if test_data['companies']:
        company_id = test_data['companies'][0]['id']
        update_data = {
            "name": "TechCorp Solutions Updated",
            "industry": "Technology",
            "size": "1000+",
            "location": "San Francisco, CA",
            "website": "https://techcorp-updated.com",
            "description": "Updated description for leading software development company",
            "status": "active"
        }
        print(f"\nUpdating company: {company_id}")
        updated_company = test_api_endpoint('PUT', f'/companies/{company_id}', update_data)
        if updated_company:
            print(f"  ✅ Updated company: {updated_company['name']}")
        else:
            print("  ❌ Failed to update company")

def test_contact_crud():
    """Test Contact CRUD operations"""
    print("\n=== Testing Contact CRUD Operations ===")
    
    if not test_data['companies']:
        print("  ❌ No companies available for contact testing")
        return
    
    # Test 1: Create contacts
    contacts_data = [
        {
            "company_id": test_data['companies'][0]['id'],
            "name": "Sarah Johnson",
            "role": "HR Director",
            "email": "sarah.johnson@techcorp.com",
            "phone": "+1-555-0123",
            "linkedin": "https://linkedin.com/in/sarahjohnson",
            "is_primary": True
        },
        {
            "company_id": test_data['companies'][0]['id'],
            "name": "Mike Chen",
            "role": "Engineering Manager",
            "email": "mike.chen@techcorp.com",
            "phone": "+1-555-0124",
            "linkedin": "https://linkedin.com/in/mikechen",
            "is_primary": False
        },
        {
            "company_id": test_data['companies'][1]['id'],
            "name": "Emily Rodriguez",
            "role": "Talent Acquisition Lead",
            "email": "emily.rodriguez@globalfinance.com",
            "phone": "+1-555-0125",
            "linkedin": "https://linkedin.com/in/emilyrodriguez",
            "is_primary": True
        }
    ]
    
    print("Creating contacts...")
    for contact_data in contacts_data:
        result = test_api_endpoint('POST', '/contacts', contact_data)
        if result:
            test_data['contacts'].append(result)
            print(f"  ✅ Created contact: {result['name']} at {result['role']}")
        else:
            print(f"  ❌ Failed to create contact: {contact_data['name']}")
    
    # Test 2: Get all contacts
    print("\nRetrieving all contacts...")
    contacts = test_api_endpoint('GET', '/contacts')
    if contacts:
        print(f"  ✅ Retrieved {len(contacts)} contacts")
    else:
        print("  ❌ Failed to retrieve contacts")
    
    # Test 3: Get contacts by company
    if test_data['companies']:
        company_id = test_data['companies'][0]['id']
        print(f"\nRetrieving contacts for company: {company_id}")
        company_contacts = test_api_endpoint('GET', f'/contacts?company_id={company_id}')
        if company_contacts:
            print(f"  ✅ Retrieved {len(company_contacts)} contacts for company")
        else:
            print("  ❌ Failed to retrieve contacts by company")
    
    # Test 4: Update contact
    if test_data['contacts']:
        contact_id = test_data['contacts'][0]['id']
        update_data = {
            "company_id": test_data['contacts'][0]['company_id'],
            "name": "Sarah Johnson-Smith",
            "role": "Senior HR Director",
            "email": "sarah.johnson-smith@techcorp.com",
            "phone": "+1-555-0123",
            "linkedin": "https://linkedin.com/in/sarahjohnsonsmith",
            "is_primary": True
        }
        print(f"\nUpdating contact: {contact_id}")
        updated_contact = test_api_endpoint('PUT', f'/contacts/{contact_id}', update_data)
        if updated_contact:
            print(f"  ✅ Updated contact: {updated_contact['name']}")
        else:
            print("  ❌ Failed to update contact")

def test_job_crud():
    """Test Job CRUD operations"""
    print("\n=== Testing Job CRUD Operations ===")
    
    if not test_data['companies']:
        print("  ❌ No companies available for job testing")
        return
    
    # Test 1: Create jobs
    jobs_data = [
        {
            "company_id": test_data['companies'][0]['id'],
            "title": "Senior Software Engineer",
            "department": "Engineering",
            "location": "San Francisco, CA",
            "job_type": "full-time",
            "experience_level": "senior",
            "salary_range": "$120,000 - $180,000",
            "description": "We are looking for a senior software engineer to join our AI team",
            "requirements": "5+ years Python experience, ML knowledge preferred",
            "status": "open"
        },
        {
            "company_id": test_data['companies'][0]['id'],
            "title": "Product Manager",
            "department": "Product",
            "location": "San Francisco, CA",
            "job_type": "full-time",
            "experience_level": "mid",
            "salary_range": "$100,000 - $140,000",
            "description": "Product manager for our AI platform",
            "requirements": "3+ years product management experience",
            "status": "open"
        },
        {
            "company_id": test_data['companies'][1]['id'],
            "title": "Financial Analyst",
            "department": "Finance",
            "location": "New York, NY",
            "job_type": "full-time",
            "experience_level": "entry",
            "salary_range": "$70,000 - $90,000",
            "description": "Entry-level financial analyst position",
            "requirements": "Finance degree, Excel proficiency",
            "status": "open"
        }
    ]
    
    print("Creating jobs...")
    for job_data in jobs_data:
        result = test_api_endpoint('POST', '/jobs', job_data)
        if result:
            test_data['jobs'].append(result)
            print(f"  ✅ Created job: {result['title']} at {result['department']}")
        else:
            print(f"  ❌ Failed to create job: {job_data['title']}")
    
    # Test 2: Get all jobs
    print("\nRetrieving all jobs...")
    jobs = test_api_endpoint('GET', '/jobs')
    if jobs:
        print(f"  ✅ Retrieved {len(jobs)} jobs")
    else:
        print("  ❌ Failed to retrieve jobs")
    
    # Test 3: Get jobs by company
    if test_data['companies']:
        company_id = test_data['companies'][0]['id']
        print(f"\nRetrieving jobs for company: {company_id}")
        company_jobs = test_api_endpoint('GET', f'/jobs?company_id={company_id}')
        if company_jobs:
            print(f"  ✅ Retrieved {len(company_jobs)} jobs for company")
        else:
            print("  ❌ Failed to retrieve jobs by company")
    
    # Test 4: Update job status
    if test_data['jobs']:
        job_id = test_data['jobs'][0]['id']
        update_data = {
            "company_id": test_data['jobs'][0]['company_id'],
            "title": "Senior Software Engineer - AI/ML",
            "department": "Engineering",
            "location": "San Francisco, CA",
            "job_type": "full-time",
            "experience_level": "senior",
            "salary_range": "$130,000 - $190,000",
            "description": "Updated job description for senior software engineer",
            "requirements": "5+ years Python, ML/AI experience required",
            "status": "open"
        }
        print(f"\nUpdating job: {job_id}")
        updated_job = test_api_endpoint('PUT', f'/jobs/{job_id}', update_data)
        if updated_job:
            print(f"  ✅ Updated job: {updated_job['title']}")
        else:
            print("  ❌ Failed to update job")

def test_candidate_crud():
    """Test Candidate CRUD operations"""
    print("\n=== Testing Candidate CRUD Operations ===")
    
    if not test_data['jobs']:
        print("  ❌ No jobs available for candidate testing")
        return
    
    # Test 1: Create candidates
    candidates_data = [
        {
            "job_id": test_data['jobs'][0]['id'],
            "company_id": test_data['companies'][0]['id'],
            "name": "Alex Thompson",
            "email": "alex.thompson@email.com",
            "phone": "+1-555-0201",
            "resume_url": "https://resume.com/alex-thompson",
            "linkedin": "https://linkedin.com/in/alexthompson",
            "skills": ["Python", "Machine Learning", "TensorFlow", "AWS"],
            "experience_years": 6,
            "status": "applied",
            "notes": "Strong ML background, previously worked at Google"
        },
        {
            "job_id": test_data['jobs'][0]['id'],
            "company_id": test_data['companies'][0]['id'],
            "name": "Maria Garcia",
            "email": "maria.garcia@email.com",
            "phone": "+1-555-0202",
            "resume_url": "https://resume.com/maria-garcia",
            "linkedin": "https://linkedin.com/in/mariagarcia",
            "skills": ["Python", "Django", "React", "PostgreSQL"],
            "experience_years": 4,
            "status": "screening",
            "notes": "Full-stack developer with strong Python skills"
        },
        {
            "job_id": test_data['jobs'][1]['id'],
            "company_id": test_data['companies'][0]['id'],
            "name": "David Kim",
            "email": "david.kim@email.com",
            "phone": "+1-555-0203",
            "linkedin": "https://linkedin.com/in/davidkim",
            "skills": ["Product Management", "Agile", "Analytics", "SQL"],
            "experience_years": 3,
            "status": "interview",
            "notes": "Product manager with B2B SaaS experience"
        }
    ]
    
    print("Creating candidates...")
    for candidate_data in candidates_data:
        result = test_api_endpoint('POST', '/candidates', candidate_data)
        if result:
            test_data['candidates'].append(result)
            print(f"  ✅ Created candidate: {result['name']} - {result['status']}")
        else:
            print(f"  ❌ Failed to create candidate: {candidate_data['name']}")
    
    # Test 2: Get all candidates
    print("\nRetrieving all candidates...")
    candidates = test_api_endpoint('GET', '/candidates')
    if candidates:
        print(f"  ✅ Retrieved {len(candidates)} candidates")
    else:
        print("  ❌ Failed to retrieve candidates")
    
    # Test 3: Get candidates by job
    if test_data['jobs']:
        job_id = test_data['jobs'][0]['id']
        print(f"\nRetrieving candidates for job: {job_id}")
        job_candidates = test_api_endpoint('GET', f'/candidates?job_id={job_id}')
        if job_candidates:
            print(f"  ✅ Retrieved {len(job_candidates)} candidates for job")
        else:
            print("  ❌ Failed to retrieve candidates by job")
    
    # Test 4: Update candidate status
    if test_data['candidates']:
        candidate_id = test_data['candidates'][0]['id']
        update_data = {
            "job_id": test_data['candidates'][0]['job_id'],
            "company_id": test_data['candidates'][0]['company_id'],
            "name": "Alex Thompson",
            "email": "alex.thompson@email.com",
            "phone": "+1-555-0201",
            "resume_url": "https://resume.com/alex-thompson",
            "linkedin": "https://linkedin.com/in/alexthompson",
            "skills": ["Python", "Machine Learning", "TensorFlow", "AWS", "Kubernetes"],
            "experience_years": 6,
            "status": "interview",
            "notes": "Moved to interview stage - impressive technical screening"
        }
        print(f"\nUpdating candidate status: {candidate_id}")
        updated_candidate = test_api_endpoint('PUT', f'/candidates/{candidate_id}', update_data)
        if updated_candidate:
            print(f"  ✅ Updated candidate: {updated_candidate['name']} - {updated_candidate['status']}")
        else:
            print("  ❌ Failed to update candidate")

def test_activity_crud():
    """Test Activity CRUD operations"""
    print("\n=== Testing Activity CRUD Operations ===")
    
    if not test_data['companies'] or not test_data['contacts']:
        print("  ❌ No companies or contacts available for activity testing")
        return
    
    # Test 1: Create activities
    activities_data = [
        {
            "company_id": test_data['companies'][0]['id'],
            "contact_id": test_data['contacts'][0]['id'],
            "type": "call",
            "subject": "Initial screening call",
            "description": "Discussed company culture and role requirements with Sarah",
            "created_by": "recruiter_jane"
        },
        {
            "company_id": test_data['companies'][0]['id'],
            "contact_id": test_data['contacts'][0]['id'],
            "type": "email",
            "subject": "Follow-up on job requirements",
            "description": "Sent detailed job description and requirements document",
            "created_by": "recruiter_jane"
        },
        {
            "company_id": test_data['companies'][1]['id'],
            "contact_id": test_data['contacts'][2]['id'] if len(test_data['contacts']) > 2 else test_data['contacts'][0]['id'],
            "type": "meeting",
            "subject": "Partnership discussion",
            "description": "Met to discuss potential collaboration opportunities",
            "created_by": "recruiter_john"
        },
        {
            "company_id": test_data['companies'][0]['id'],
            "type": "note",
            "subject": "Company research notes",
            "description": "Researched company's recent funding round and expansion plans",
            "created_by": "recruiter_jane"
        }
    ]
    
    print("Creating activities...")
    for activity_data in activities_data:
        result = test_api_endpoint('POST', '/activities', activity_data)
        if result:
            test_data['activities'].append(result)
            print(f"  ✅ Created activity: {result['type']} - {result['subject']}")
        else:
            print(f"  ❌ Failed to create activity: {activity_data['subject']}")
    
    # Test 2: Get all activities
    print("\nRetrieving all activities...")
    activities = test_api_endpoint('GET', '/activities')
    if activities:
        print(f"  ✅ Retrieved {len(activities)} activities")
    else:
        print("  ❌ Failed to retrieve activities")
    
    # Test 3: Get activities by company
    if test_data['companies']:
        company_id = test_data['companies'][0]['id']
        print(f"\nRetrieving activities for company: {company_id}")
        company_activities = test_api_endpoint('GET', f'/activities?company_id={company_id}')
        if company_activities:
            print(f"  ✅ Retrieved {len(company_activities)} activities for company")
        else:
            print("  ❌ Failed to retrieve activities by company")
    
    # Test 4: Get activities by contact
    if test_data['contacts']:
        contact_id = test_data['contacts'][0]['id']
        print(f"\nRetrieving activities for contact: {contact_id}")
        contact_activities = test_api_endpoint('GET', f'/activities?contact_id={contact_id}')
        if contact_activities:
            print(f"  ✅ Retrieved {len(contact_activities)} activities for contact")
        else:
            print("  ❌ Failed to retrieve activities by contact")

def test_quick_actions():
    """Test Quick Action endpoints"""
    print("\n=== Testing Quick Action Endpoints ===")
    
    if not test_data['companies']:
        print("  ❌ No companies available for quick action testing")
        return
    
    # Test 1: Log call quick action
    call_data = {
        "company_id": test_data['companies'][0]['id'],
        "contact_id": test_data['contacts'][0]['id'] if test_data['contacts'] else None,
        "subject": "Quick call about upcoming positions",
        "description": "Brief call to discuss Q1 hiring plans",
        "created_by": "recruiter_sarah"
    }
    
    print("Testing log call quick action...")
    result = test_api_endpoint('POST', '/quick-actions/log-call', call_data)
    if result:
        print(f"  ✅ Logged call: {result['message']}")
    else:
        print("  ❌ Failed to log call")
    
    # Test 2: Send email quick action
    email_data = {
        "company_id": test_data['companies'][0]['id'],
        "contact_id": test_data['contacts'][0]['id'] if test_data['contacts'] else None,
        "subject": "Job opportunities at TechCorp",
        "description": "Sent information about new openings in engineering team",
        "created_by": "recruiter_sarah"
    }
    
    print("Testing send email quick action...")
    result = test_api_endpoint('POST', '/quick-actions/send-email', email_data)
    if result:
        print(f"  ✅ Logged email: {result['message']}")
    else:
        print("  ❌ Failed to log email")
    
    # Test 3: Add note quick action
    note_data = {
        "company_id": test_data['companies'][0]['id'],
        "subject": "Company culture insights",
        "description": "Company emphasizes work-life balance and remote work flexibility",
        "created_by": "recruiter_sarah"
    }
    
    print("Testing add note quick action...")
    result = test_api_endpoint('POST', '/quick-actions/add-note', note_data)
    if result:
        print(f"  ✅ Added note: {result['message']}")
    else:
        print("  ❌ Failed to add note")

def test_company_summary():
    """Test Company Summary endpoint"""
    print("\n=== Testing Company Summary Endpoint ===")
    
    if not test_data['companies']:
        print("  ❌ No companies available for summary testing")
        return
    
    company_id = test_data['companies'][0]['id']
    print(f"Getting summary for company: {company_id}")
    
    summary = test_api_endpoint('GET', f'/companies/{company_id}/summary')
    if summary:
        print(f"  ✅ Retrieved company summary")
        print(f"    Company: {summary['company']['name']}")
        print(f"    Stats: {summary['stats']}")
        print(f"    Recent activities: {len(summary['recent_activities'])}")
    else:
        print("  ❌ Failed to retrieve company summary")

def test_error_handling():
    """Test error handling for invalid requests"""
    print("\n=== Testing Error Handling ===")
    
    # Test 1: Get non-existent company
    print("Testing non-existent company...")
    result = test_api_endpoint('GET', '/companies/non-existent-id', expected_status=404)
    if result is not None:
        print("  ✅ Properly handled non-existent company")
    else:
        print("  ❌ Error handling failed for non-existent company")
    
    # Test 2: Create company with missing required field
    print("Testing invalid company creation...")
    invalid_data = {"industry": "Tech"}  # Missing required 'name' field
    result = test_api_endpoint('POST', '/companies', invalid_data, expected_status=422)
    if result is not None:
        print("  ✅ Properly handled invalid company data")
    else:
        print("  ❌ Error handling failed for invalid company data")
    
    # Test 3: Update non-existent contact
    print("Testing non-existent contact update...")
    update_data = {
        "company_id": "test-id",
        "name": "Test Contact",
        "role": "Test Role"
    }
    result = test_api_endpoint('PUT', '/contacts/non-existent-id', update_data, expected_status=404)
    if result is not None:
        print("  ✅ Properly handled non-existent contact update")
    else:
        print("  ❌ Error handling failed for non-existent contact update")

def run_all_tests():
    """Run all backend API tests"""
    print("🚀 Starting Comprehensive Backend API Testing")
    print("=" * 60)
    
    try:
        # Test CRUD operations in order
        test_company_crud()
        test_contact_crud()
        test_job_crud()
        test_candidate_crud()
        test_activity_crud()
        
        # Test special endpoints
        test_quick_actions()
        test_company_summary()
        
        # Test error handling
        test_error_handling()
        
        print("\n" + "=" * 60)
        print("🎉 Backend API Testing Complete!")
        
        # Print summary
        print(f"\nTest Data Summary:")
        print(f"  Companies created: {len(test_data['companies'])}")
        print(f"  Contacts created: {len(test_data['contacts'])}")
        print(f"  Jobs created: {len(test_data['jobs'])}")
        print(f"  Candidates created: {len(test_data['candidates'])}")
        print(f"  Activities created: {len(test_data['activities'])}")
        
    except Exception as e:
        print(f"\n❌ Testing failed with error: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)