#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hackmate_backend.settings')
django.setup()

from teams.models import TeamInvitation, Team

# Clean up pending invitations
invitations = TeamInvitation.objects.filter(status='pending')
print(f'Found {invitations.count()} pending invitations')

for inv in invitations:
    print(f'  ID: {inv.id}, Status: {inv.status}, Created: {inv.created_at}')
    
    # Also clean up temporary teams
    team = inv.team
    if team.status == 'forming' and team.teammembership_set.filter(status='active').count() == 0:
        print(f'  Deleting temporary team: {team.name}')
        team.delete()  # This will cascade delete the invitation
    else:
        print(f'  Deleting invitation only')
        inv.delete()

print('Cleanup complete!')
