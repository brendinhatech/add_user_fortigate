# Fortigate User Automation

Python script to automate the creation of administrative users on multiple Fortigate firewalls via SSH.

## Technologies
- Python
- Netmiko
- Pandas

## Features
- Connects via SSH to multiple firewalls
- Reads device inventory from an Excel file
- Automatically creates administrative users

## Installation

Install the required dependencies:

pip install -r requirements.txt

## Inventory File Structure

The script expects an Excel file with the following structure:

ip              port
192.168.1.1     22
192.168.1.2     22

## Usage

Run the script with:

python add_user_fortigate.py

Notes

- Credentials should be stored using environment variables for security.
- The inventory file containing real infrastructure IP addresses should not be committed to GitHub.

Disclaimer

This script is intended for educational and automation practice purposes.
Always test automation scripts in a controlled environment before using them in production.
-----------------------------------------------------------------------------------------------------------
# PT-BR
Script em Python para automação de criação de usuários em múltiplos firewalls Fortigate.

## Tecnologias

- Python
- Netmiko
- Pandas

## Funcionalidades

- Conecta via SSH em múltiplos firewalls
- Lê inventário de dispositivos via Excel
- Cria usuários automaticamente

## Instalação

pip install -r requirements.txt

## Estrutura da planilha

| ip | porta |
|----|------|
| 192.168.1.1 | 22 |

## Execução

python add_user_fortigate.py
