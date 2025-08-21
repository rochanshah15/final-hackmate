import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hackmate_backend.settings')
django.setup()

from teams.serializers import TeamListSerializer, TeamInvitationSerializer
from teams.models import Team, TeamInvitation
from users.models import User

print("=== Testing Team Status ===")
teams = Team.objects.all()

for team in teams:
    print(f'Team: {team.name}')
    print(f'  Status: {team.status}')
    print(f'  Members: {team.current_member_count}/{team.max_members}')
    print(f'  Is Full: {team.is_full}')
    print()

print("=== Testing Invitations ===")
# Test for a specific user (vrajesh who sent invitations)
try:
    user = User.objects.get(name='vrajesh')
    sent_invitations = TeamInvitation.objects.filter(inviter=user)
    
    print(f"Invitations sent by {user.name}:")
    for inv in sent_invitations:
        print(f"  To: {inv.invitee.name} | Status: {inv.status} | Team: {inv.team.name}")
    
    print(f"\nAPI Response for sent invitations:")
    serializer = TeamInvitationSerializer(sent_invitations, many=True)
    for inv_data in serializer.data:
        print(f"  To: {inv_data['invitee']['name']} | Status: {inv_data['status']} | Team: {inv_data['team_name']}")
        
except User.DoesNotExist:
    print("User 'vrajesh' not found")

print("\n=== All Invitations ===")
all_invitations = TeamInvitation.objects.all()
for inv in all_invitations:
    print(f"From: {inv.inviter.name} → To: {inv.invitee.name} | Status: {inv.status} | Team: {inv.team.name}")
