# OTBackupper - First opensource system to backup OT environment

## How does it work
Since every OT enviroment is (probabily) protected by a VPN, OTBackupper is a software that tries to create a profile of a remote system in order to backup it.
The backup configuration can be setup creating a profile and then tasks can be automated to perfom a backup simply clicking a button.

- No manual configuration everytime
- No password to input
- No external complex tools

## Development
This tool will include the capability to backup:

- Ignition Gateways
- PostgreSQL DB
- Folder on the OS 

## Initial phase of development

### Commands
`python backend\app.py` to start backend
`flask run` on the frontend folder to start frontend 