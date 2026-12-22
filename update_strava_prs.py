#!/usr/bin/env python3
"""
Strava Personal Records Widget Generator
Creates SVG widgets for 5K, 10K, and 21K PRs
"""

import json
import requests
from datetime import datetime
from pathlib import Path

from strava_log_style import record_panel
from update_strava_widget import iter_public_activities

def refresh_strava_token():
    """Refresh Strava access token if expired"""
    strava_tokens_path = Path(__file__).parent / 'strava_tokens.json'
    
    if not strava_tokens_path.exists():
        print("❌ Strava tokens file not found")
        return None
    
    with open(strava_tokens_path, 'r') as f:
        tokens = json.load(f)
    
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
        
        with open(strava_tokens_path, 'w') as f:
            json.dump(new_tokens, f, indent=2)
        
        print("✅ Strava token refreshed successfully")
        return new_tokens.get('access_token')
    
    except Exception as e:
        print(f"❌ Error refreshing token: {e}")
        return None

def get_strava_prs(access_token):
    """Get PRs for 5K, 10K, and 21K distances"""
    all_runs = [
        activity for activity in iter_public_activities(access_token)
        if activity.get('type') == 'Run'
    ]
    
    print(f"✅ Fetched {len(all_runs)} running activities")
    
    # Define distance ranges (in km)
    distance_ranges = {
        '5K': (4.5, 5.5),
        '10K': (9.5, 10.5),
        '21K': (20.0, 23.0)  # Half marathon (expanded range to catch all 21K+ races)
    }
    
    prs = {}
    
    for distance_name, (min_km, max_km) in distance_ranges.items():
        matching_runs = []
        
        for run in all_runs:
            distance_km = run['distance'] / 1000
            if min_km <= distance_km <= max_km:
                matching_runs.append({
                    'name': run['name'],
                    'date': datetime.fromisoformat(run['start_date_local'].replace('Z', '+00:00')),
                    'distance': distance_km,
                    'time': run['moving_time'],
                    'pace': run['moving_time'] / distance_km / 60,  # min/km
                    'avg_hr': run.get('average_heartrate'),
                    'max_hr': run.get('max_heartrate'),
                    'elevation': run.get('total_elevation_gain', 0),
                    'url': f"https://www.strava.com/activities/{run['id']}"
                })
        
        # Sort by time (fastest first) and get top 3
        matching_runs.sort(key=lambda x: x['time'])
        prs[distance_name] = matching_runs[:3]
        
        print(f"  {distance_name}: Found {len(matching_runs)} runs, top 3 selected")
    
    return prs

def generate_pr_svg(distance_name, runs):
    """Format public run metrics for the Monolith record panel."""
    records = []
    for run in runs:
        total_seconds = int(run['time'])
        minutes, seconds = divmod(total_seconds, 60)
        if distance_name == '21K' and minutes >= 60:
            hours, minutes = divmod(minutes, 60)
            time = f'{hours}h {minutes:02d}m {seconds:02d}s'
        elif distance_name == '21K':
            time = f'{minutes}m {seconds:02d}s'
        else:
            time = f'{minutes}:{seconds:02d}'

        pace_minutes = int(run['pace'])
        pace_seconds = int((run['pace'] - pace_minutes) * 60)
        records.append({
            'time': time,
            'pace': f'{pace_minutes}:{pace_seconds:02d} /km',
            'date': run['date'].strftime('%b %d, %Y'),
            'hr': f"{int(run['avg_hr'])} bpm" if run['avg_hr'] else '',
        })

    return record_panel(distance_name, records)


def main():
    print("🚀 Strava PR Widget Generator\n")
    
    # Get access token
    access_token = refresh_strava_token()
    if not access_token:
        raise SystemExit("Could not get a valid Strava access token.")
    
    # Get PRs
    prs = get_strava_prs(access_token)
    
    # Generate SVG widgets
    assets_dir = Path(__file__).parent / 'assets'
    assets_dir.mkdir(exist_ok=True)
    
    for distance_name, runs in prs.items():
        svg_content = generate_pr_svg(distance_name, runs)
        
        # Save SVG
        filename = f'strava-pr-{distance_name.lower()}.svg'
        svg_path = assets_dir / filename
        
        with open(svg_path, 'w', encoding='utf-8') as f:
            f.write(svg_content)
        
        print(f"✅ {distance_name} widget saved to {svg_path}")
        
        if runs:
            print(f"   Top time: {int(runs[0]['time']//60)}:{int(runs[0]['time']%60):02d}")
    
    print("\n✅ All PR widgets generated successfully!")

if __name__ == '__main__':
    main()
