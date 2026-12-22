#!/usr/bin/env python3
"""
Strava Activities Widget Generator
Creates an SVG widget with the last 6 Strava activities
"""

import json
import os
import requests
from collections.abc import Iterator
from datetime import datetime
from pathlib import Path
from xml.etree import ElementTree
from xml.sax.saxutils import escape

from strava_log_style import ACCENT, INK, LINE, MUTED, PANEL, footer, panel, text


def load_strava_tokens():
    """Load Strava tokens from env vars or fallback to local JSON file.
    Returns (tokens_dict, file_path_or_None)."""
    client_id = os.environ.get('STRAVA_CLIENT_ID')
    client_secret = os.environ.get('STRAVA_CLIENT_SECRET')
    refresh_token = os.environ.get('STRAVA_REFRESH_TOKEN')
    access_token = os.environ.get('STRAVA_ACCESS_TOKEN')
    expires_at = float(os.environ.get('STRAVA_EXPIRES_AT', '0'))

    if all([client_id, client_secret, refresh_token]):
        print("🔑 Using Strava credentials from environment variables")
        return {
            'client_id': client_id,
            'client_secret': client_secret,
            'refresh_token': refresh_token,
            'access_token': access_token,
            'expires_at': expires_at,
        }, None  # no file to write back to

    # Fallback to local file (never committed to git)
    strava_tokens_path = Path(__file__).parent / 'strava_tokens.json'
    if not strava_tokens_path.exists():
        print("❌ Strava tokens file not found and env vars not set")
        return None, None

    with open(strava_tokens_path, 'r') as f:
        tokens = json.load(f)
    return tokens, strava_tokens_path


def refresh_strava_token():
    """Refresh Strava access token if expired."""
    tokens, strava_tokens_path = load_strava_tokens()

    if tokens is None:
        return None

    expires_at = tokens.get('expires_at', 0)
    current_time = datetime.now().timestamp()

    if current_time < expires_at:
        print("✅ Strava token still valid")
        return tokens.get('access_token')

    print("🔄 Strava token expired, refreshing...")

    refresh_token = tokens.get('refresh_token')
    client_id = tokens.get('client_id')
    client_secret = tokens.get('client_secret')

    if not all([refresh_token, client_id, client_secret]):
        print("❌ Missing token credentials")
        return None

    token_url = "https://www.strava.com/oauth/token"
    token_data = {
        "client_id": client_id,
        "client_secret": client_secret,
        "refresh_token": refresh_token,
        "grant_type": "refresh_token"
    }

    try:
        response = requests.post(token_url, data=token_data)
        response.raise_for_status()

        new_tokens = response.json()
        new_tokens['client_id'] = client_id
        new_tokens['client_secret'] = client_secret

        if strava_tokens_path:
            with open(strava_tokens_path, 'w') as f:
                json.dump(new_tokens, f, indent=2)

        print("✅ Strava token refreshed successfully")
        return new_tokens.get('access_token')

    except Exception as e:
        print(f"❌ Error refreshing token: {e}")
        return None


def iter_public_activities(access_token: str) -> Iterator[dict]:
    """Yield activities explicitly marked public, newest first."""
    headers = {"Authorization": f"Bearer {access_token}"}
    page = 1
    while True:
        response = requests.get(
            "https://www.strava.com/api/v3/athlete/activities",
            headers=headers,
            params={"per_page": 200, "page": page},
            timeout=20,
        )
        response.raise_for_status()
        activities = response.json()
        for activity in activities:
            if activity.get("visibility") == "everyone" and not activity.get("private"):
                yield activity
        if len(activities) < 200:
            return
        page += 1


def get_strava_activities():
    """Get the latest six public activities from Strava."""
    access_token = refresh_strava_token()

    if not access_token:
        print("❌ Could not get valid access token")
        return []

    try:
        headers = {"Authorization": f"Bearer {access_token}"}

        formatted_activities = []
        for activity in iter_public_activities(access_token):
            activity_id = activity.get('id')

            # Fetch detailed activity to get calories
            detailed_response = requests.get(
                f"https://www.strava.com/api/v3/activities/{activity_id}",
                headers=headers,
                timeout=20,
            )

            if detailed_response.status_code == 200:
                detailed_activity = detailed_response.json()
                calories = detailed_activity.get('calories', 0)
            else:
                calories = 0

            distance_km = activity.get('distance', 0) / 1000
            moving_time = activity.get('moving_time', 0)
            activity_type = activity.get('type', 'Activity')

            # Format time
            hours = moving_time // 3600
            minutes = (moving_time % 3600) // 60
            seconds = moving_time % 60
            if hours > 0:
                time_str = f"{hours}h {minutes}m"
            else:
                time_str = f"{minutes}m {seconds}s"

            # Date
            start_date = activity.get('start_date_local', '')
            date_str = ""
            if start_date:
                dt = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
                date_str = dt.strftime('%b %d, %Y')

            # Heart rate
            avg_hr = activity.get('average_heartrate', 0)
            hr_str = f"{int(avg_hr)} bpm" if avg_hr > 0 else "N/A"

            # Calories from API or N/A
            calories_str = f"{int(calories)}" if calories > 0 else "N/A"

            # Distance (only for Run/Walk)
            distance_str = ""
            if activity_type in ['Run', 'Walk']:
                distance_str = f"{distance_km:.2f} km"

            formatted_activities.append({
                'name': activity.get('name', 'Unnamed'),
                'type': activity_type,
                'distance': distance_str,
                'time': time_str,
                'date': date_str,
                'hr': hr_str,
                'calories': calories_str
            })
            if len(formatted_activities) == 6:
                break

        return formatted_activities

    except Exception as e:
        print(f"❌ Error processing Strava activities: {e}")
        return []


def generate_strava_svg(activities):
    """Render the activity log without changing the public website's SVG data contract."""
    width = 1200
    height = 171 + 57 * len(activities)
    svg = panel(width, height, 'FITNESS.LOG', 'Personal Fitness Log', 'RECENT PUBLIC ACTIVITIES / NEWEST FIRST')
    svg += f'  <defs><clipPath id="activity-column"><rect x="24" y="134" width="456" height="{height-166}"/></clipPath></defs>\n'
    svg += f'  <rect x="1" y="102" width="1198" height="32" fill="{PANEL}"/>\n'
    for position, label in ((24, 'ACTIVITY / DATE'), (500, 'MOVING TIME'), (650, 'AVG HR'), (800, 'CALORIES'), (1000, 'DISTANCE')):
        svg += text(position, 123, label, size=15, color=MUTED, bold=True)

    for index, activity in enumerate(activities):
        row_y = 158 + index * 57
        svg += f'  <path d="M1 {row_y-24}h1198" stroke="{LINE}"/>\n'
        name = activity['name']
        if len(name) > 38:
            name = name[:35] + '...'
        kind = {'Run': 'RUN', 'Walk': 'WALK', 'Ride': 'RIDE'}.get(activity['type'], 'WORKOUT')
        svg += f'  <text x="24" y="{row_y}" font-size="15.5" font-weight="700" fill="{INK}" clip-path="url(#activity-column)"><tspan fill="{ACCENT}">[{kind}]</tspan> {escape(name)}</text>\n'
        svg += text(24, row_y+18, activity['date'], size=15, color=MUTED)
        svg += text(500, row_y, activity['time'], size=20)
        svg += text(650, row_y, activity['hr'], size=20)
        calories = activity['calories']
        svg += text(800, row_y, f'{calories} kcal' if calories != 'N/A' else 'N/A', size=20)
        svg += text(1000, row_y, activity['distance'] or '—', size=20)

    return svg + footer(width, height, f'{len(activities):02d} ENTRIES')


def main():
    print("🚀 Strava Widget Generator\n")

    # Get activities
    activities = get_strava_activities()

    if not activities:
        raise SystemExit("Could not fetch public Strava activities; leaving the widget unchanged.")

    print(f"\nFetched {len(activities)} public activities.")

    # Generate SVG
    svg_content = generate_strava_svg(activities)
    ElementTree.fromstring(svg_content)

    # Save SVG
    svg_path = Path(__file__).parent / 'assets' / 'strava-widget.svg'
    svg_path.parent.mkdir(exist_ok=True)

    with open(svg_path, 'w', encoding='utf-8') as f:
        f.write(svg_content)

    print(f"\n✅ SVG widget saved to {svg_path}")
    print("✅ Process completed successfully!")


if __name__ == '__main__':
    main()
