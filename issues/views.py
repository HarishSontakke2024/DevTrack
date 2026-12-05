
import json
from pathlib import Path

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import (
    Reporter,
    Issue,
    CriticalIssue,
    LowPriorityIssue
)


BASE_DIR = Path(__file__).resolve().parent.parent

REPORTERS_FILE = BASE_DIR / 'reporters.json'
ISSUES_FILE = BASE_DIR / 'issues.json'


# Read JSON file
def read_data(file_path):
    if not file_path.exists():
        return []

    with open(file_path, 'r') as f:
        return json.load(f)


# Write JSON file
def write_data(file_path, data):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)


# Parse request JSON
def get_request_data(request):
    try:
        return json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        raise ValueError("Invalid JSON data")


# --------------------------------
# REPORTER ENDPOINTS
# --------------------------------

@csrf_exempt
def reporters_api(request):

    # POST: Create reporter
    if request.method == 'POST':

        try:
            data = get_request_data(request)

            reporter = Reporter(
                id=int(data['id']),
                name=data['name'],
                email=data['email'],
                team=data['team']
            )

            reporter.validate()

            reporters = read_data(REPORTERS_FILE)

            if any(r['id'] == reporter.id for r in reporters):
                return JsonResponse(
                    {'error': 'Reporter ID already exists'},
                    status=400
                )

            reporter_data = reporter.to_dict()

            reporters.append(reporter_data)

            write_data(REPORTERS_FILE, reporters)

            return JsonResponse(
                reporter_data,
                status=201
            )

        except (ValueError, KeyError, TypeError) as e:
            return JsonResponse(
                {'error': str(e) if isinstance(e, ValueError)
                 else 'Invalid or missing fields'},
                status=400
            )

    # GET: Get reporters
    elif request.method == 'GET':

        reporters = read_data(REPORTERS_FILE)

        reporter_id = request.GET.get('id')

        if reporter_id:

            try:
                reporter_id = int(reporter_id)
            except ValueError:
                return JsonResponse(
                    {'error': 'Invalid reporter ID'},
                    status=400
                )

            for reporter in reporters:
                if reporter['id'] == reporter_id:
                    return JsonResponse(reporter, status=200)

            return JsonResponse(
                {'error': 'Reporter not found'},
                status=404
            )

        return JsonResponse(
            reporters,
            safe=False,
            status=200
        )

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )


# --------------------------------
# ISSUE ENDPOINTS
# --------------------------------

@csrf_exempt
def issues_api(request):

    # POST: Create issue
    if request.method == 'POST':

        try:
            data = get_request_data(request)

            priority = data['priority']

            issue_arguments = {
                'id': int(data['id']),
                'title': data['title'],
                'description': data.get('description', ''),
                'status': data['status'],
                'priority': priority,
                'reporter_id': int(data['reporter_id'])
            }

            # Select subclass based on priority
            if priority == 'critical':
                issue = CriticalIssue(**issue_arguments)

            elif priority == 'low':
                issue = LowPriorityIssue(**issue_arguments)

            else:
                issue = Issue(**issue_arguments)

            # Validate issue
            issue.validate()

            # Check reporter exists
            reporters = read_data(REPORTERS_FILE)

            reporter_exists = any(
                r['id'] == issue.reporter_id
                for r in reporters
            )

            if not reporter_exists:
                return JsonResponse(
                    {'error': 'Reporter not found'},
                    status=400
                )

            # Read existing issues
            issues = read_data(ISSUES_FILE)

            if any(i['id'] == issue.id for i in issues):
                return JsonResponse(
                    {'error': 'Issue ID already exists'},
                    status=400
                )

            # Convert object into dictionary
            response_data = issue.to_dict()

            # Add describe message
            response_data['message'] = issue.describe()

            # Save issue without message
            issues.append(issue.to_dict())

            write_data(ISSUES_FILE, issues)

            return JsonResponse(
                response_data,
                status=201
            )

        except (ValueError, KeyError, TypeError) as e:
            return JsonResponse(
                {'error': str(e) if isinstance(e, ValueError)
                 else 'Invalid or missing fields'},
                status=400
            )

    # GET: Get issues
    elif request.method == 'GET':

        issues = read_data(ISSUES_FILE)

        issue_id = request.GET.get('id')
        status_filter = request.GET.get('status')

        # Get issue by ID
        if issue_id:

            try:
                issue_id = int(issue_id)
            except ValueError:
                return JsonResponse(
                    {'error': 'Invalid issue ID'},
                    status=400
                )

            for issue in issues:
                if issue['id'] == issue_id:
                    return JsonResponse(issue, status=200)

            return JsonResponse(
                {'error': 'Issue not found'},
                status=404
            )

        # Filter issues by status
        if status_filter:

            if status_filter not in Issue.VALID_STATUSES:
                return JsonResponse(
                    {'error': 'Invalid status'},
                    status=400
                )

            issues = [
                issue for issue in issues
                if issue['status'] == status_filter
            ]

        return JsonResponse(
            issues,
            safe=False,
            status=200
        )

    return JsonResponse(
        {'error': 'Method not allowed'},
        status=405
    )
