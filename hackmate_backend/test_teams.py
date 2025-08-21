import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hackmate_backend.settings')
django.setup()

from teams.serializers import TeamListSerializer
from teams.models import Team

# Test the jignesh+vrajesh team
team = Team.objects.get(name='Team jignesh+vrajesh')
print(f'Team: {team.name}')
print(f'Leader: {team.team_leader.name}')
print(f'Member count: {team.current_member_count}')

serializer = TeamListSerializer(team)
print('\nSerialized members:')
for member in serializer.data['members']:
    print(f'  - {member["name"]} ({member["role"]})')

print(f'\nTotal members in API response: {len(serializer.data["members"])}')
print(f'Current member count property: {team.current_member_count}')
