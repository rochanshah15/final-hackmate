#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hackmate_backend.settings')
django.setup()

from teams.models import Team, TeamInvitation, TeamMembership
from hackathons.models import Hackathon
from users.models import User
from django.db.models import Q

def test_invitation_tracking():
    print("=== Testing Invitation Tracking ===")
    
    # Test for vrajesh user (who sent invitations)
    try:
        vrajesh = User.objects.get(email='vrajesh@gmail.com')
        print(f"\nTesting for user: {vrajesh.name} ({vrajesh.email})")
        
        # Test sent invitations
        sent_invitations = TeamInvitation.objects.filter(inviter=vrajesh)
        print(f"\nInvitations sent by {vrajesh.name}: {sent_invitations.count()}")
        
        for invitation in sent_invitations:
            print(f"  To: {invitation.invitee.name} | Team: {invitation.team.name} | Status: {invitation.status}")
        
        # Test received invitations
        received_invitations = TeamInvitation.objects.filter(invitee=vrajesh)
        print(f"\nInvitations received by {vrajesh.name}: {received_invitations.count()}")
        
        for invitation in received_invitations:
            print(f"  From: {invitation.inviter.name} | Team: {invitation.team.name} | Status: {invitation.status}")
            
        # Test team memberships
        memberships = TeamMembership.objects.filter(user=vrajesh)
        print(f"\nTeam memberships for {vrajesh.name}: {memberships.count()}")
        
        for membership in memberships:
            print(f"  Team: {membership.team.name} | Status: {membership.status} | Role: {membership.role}")
            
    except User.DoesNotExist:
        print("User vrajesh@gmail.com not found")
    
    # Test overall invitation statistics
    print("\n=== Overall Invitation Statistics ===")
    total_invitations = TeamInvitation.objects.all().count()
    pending_invitations = TeamInvitation.objects.filter(status='pending').count()
    accepted_invitations = TeamInvitation.objects.filter(status='accepted').count()
    declined_invitations = TeamInvitation.objects.filter(status='declined').count()
    
    print(f"Total invitations: {total_invitations}")
    print(f"Pending invitations: {pending_invitations}")
    print(f"Accepted invitations: {accepted_invitations}")
    print(f"Declined invitations: {declined_invitations}")
    
    # Test team status
    print("\n=== Team Status Check ===")
    teams = Team.objects.all()
    for team in teams:
        print(f"Team: {team.name}")
        print(f"  Status: {team.status}")
        print(f"  Members: {team.current_member_count}/{team.max_members}")
        print(f"  Is Full: {team.is_full}")
        
        # Check if team status is correct
        if team.current_member_count >= team.max_members and team.status != 'full':
            print(f"  ⚠️  WARNING: Team should be 'full' but is '{team.status}'")
        elif team.current_member_count < team.max_members and team.status == 'full':
            print(f"  ⚠️  WARNING: Team should not be 'full' but is '{team.status}'")
        else:
            print(f"  ✅ Team status is correct")

if __name__ == "__main__":
    test_invitation_tracking()
