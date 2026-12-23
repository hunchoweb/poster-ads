# Setting up OpenRouter

One key reaches many image models, and you pay per picture. The person does these steps, because they involve their password, their card and a secret key.

1. **Account.** Sign up at openrouter.ai.
2. **Credit.** Buy a small amount at openrouter.ai/settings/credits; $5 is plenty to start. Leave auto top-up off. There is a card fee, shown before paying.
3. **Key.** At openrouter.ai/keys, create a key with a credit limit equal to what they are happy to spend. It is shown once.
4. **Save it on the computer**, outside the chat and outside the project files:

   macOS, in Terminal. It asks for the key; nothing shows while pasting, which is normal:
   ```bash
   security add-generic-password -U -a "$USER" -s OPENROUTER_API_KEY -w
   ```
   Windows, in PowerShell, then restart the AI tool:
   ```powershell
   [Environment]::SetEnvironmentVariable("OPENROUTER_API_KEY", (Read-Host "Paste the key"), "User")
   ```
   Linux: set `OPENROUTER_API_KEY` in the shell profile, then restart the AI tool.

Keep the key out of the conversation, prompts, code and anything shared. If it is ever pasted into a chat, tell them to delete it on the keys page and make a new one.

To check that it works, make one picture with `--models muse`, which costs about one cent. Never print the key to check it.
