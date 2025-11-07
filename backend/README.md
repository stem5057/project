Core Task: Build a service that syncs team/user data from an external directory API to a local cache, then updates associated tickets in a tracking system with current team assignments.

## Requirements  

**Business Context**:

* Your organization has a team roster API (think LDAP/directory service) that is the source of truth for team membership  
* You have a ticket tracking system (Jira-like) where tickets are assigned to team members  
* Some team members change teams, leave, or join; tickets need to reflect current assignments  
* The roster API is rate-limited and slow; the ticket system has occasional downtime

**Technical Specs**:

1. Fetch team/user data from a mock REST API endpoint  
2. Cache relevant data in suitable storage  
3. For tickets assigned to users who changed teams, update a "Current Team" field  
4. Sync should be triggered based on received events (webhook) and on schedule
