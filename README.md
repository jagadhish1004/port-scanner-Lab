git --version
git version 2.53.0
                                                                                                                                                            
┌──(kali㉿kali)-[~]
└─$ mkdir port-scanner-lab
                                                                                                                                                            
┌──(kali㉿kali)-[~]
└─$ cd port-scanner-lab
                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git init     
hint: Using 'master' as the name for the initial branch. This default branch name
hint: will change to "main" in Git 3.0. To configure the initial branch name
hint: to use in all of your new repositories, which will suppress this warning,
hint: call:
hint:
hint:   git config --global init.defaultBranch <name>
hint:
hint: Names commonly chosen instead of 'master' are 'main', 'trunk' and
hint: 'development'. The just-created branch can be renamed via this command:
hint:
hint:   git branch -m <name>
hint:
hint: Disable this message with "git config set advice.defaultBranchName false"
Initialized empty Git repository in /home/kali/port-scanner-lab/.git/
                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ mkdir -p docs
                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ nano docs/ETHICAL_USE.md

                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ nano README.md
                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ nano docs/SETUP.md
                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ mkdir -p src/port_scanner
                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ nano src/port_scanner/port_scanner.py

                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ chmod +x src/port_scanner/port_scanner.py
                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ nano src/port_scanner/README.md
                                                                                                                                                            
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ bash           
┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ nano .gitignore

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        README.md
        docs/
        src/

nothing added to commit but untracked files present (use "git add" to track)

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git add .                                                                                                                                                

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git commit -m "Initial project structure + ethical use docs + python scanner"                                                                            
[master (root-commit) d5b9800] Initial project structure + ethical use docs + python scanner
 6 files changed, 145 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 README.md
 create mode 100644 docs/ETHICAL_USE.md
 create mode 100644 docs/SETUP.md
 create mode 100644 src/port_scanner/README.md
 create mode 100755 src/port_scanner/port_scanner.py

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git remote add origin https://github.com/YOUR_USERNAME/port-scanner-lab.git                                                                              

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git remote -v
origin  https://github.com/YOUR_USERNAME/port-scanner-lab.git (fetch)
origin  https://github.com/YOUR_USERNAME/port-scanner-lab.git (push)

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git branch -M main                                                                                                                                       

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git push -u origin main
Username for 'https://github.com': jagadhish1004
Password for 'https://jagadhish1004@github.com': 
remote: Invalid username or token. Password authentication is not supported for Git operations.
fatal: Authentication failed for 'https://github.com/YOUR_USERNAME/port-scanner-lab.git/'

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git push -u origin main                                                                                                                                  
Username for 'https://github.com': jagadhish1004
Password for 'https://jagadhish1004@github.com': 
remote: Invalid username or token. Password authentication is not supported for Git operations.
fatal: Authentication failed for 'https://github.com/YOUR_USERNAME/port-scanner-lab.git/'

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ ssh-keygen -t ed25519 -C "jagadhish1004@users.noreply.github.com"                                                                                        
Generating public/private ed25519 key pair.
Enter file in which to save the key (/home/kali/.ssh/id_ed25519): 
/home/kali/.ssh/id_ed25519 already exists.
Overwrite (y/n)? y
Enter passphrase for "/home/kali/.ssh/id_ed25519" (empty for no passphrase): 
Enter same passphrase again: 
Your identification has been saved in /home/kali/.ssh/id_ed25519
Your public key has been saved in /home/kali/.ssh/id_ed25519.pub
The key fingerprint is:
SHA256:T+2J7iKJCqgoGT4jhGpuu+APHGD1A46yRpi3sxtcZ20 jagadhish1004@users.noreply.github.com
The key's randomart image is:
+--[ED25519 256]--+
|   o             |
|..+ o            |
|=+.. o           |
|=o .  ..   .     |
|ooo . o E . .    |
|*o.+ o . o o .   |
|B=+  . .  o o    |
|XB.o. o ..       |
|O=Oo   . oo      |
+----[SHA256]-----+

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ eval "$(ssh-agent -s)"                                                                                                                                   
Agent pid 38301

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ ssh-add ~/.ssh/id_ed25519                                                                                                                                
Identity added: /home/kali/.ssh/id_ed25519 (jagadhish1004@users.noreply.github.com)

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ ssh -T git@github.com                                                                                                                                    
The authenticity of host 'github.com (20.207.73.82)' can't be established.
ED25519 key fingerprint is: SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? y
Please type 'yes', 'no' or the fingerprint: yes
Warning: Permanently added 'github.com' (ED25519) to the list of known hosts.
git@github.com: Permission denied (publickey).

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git remote -v                                                                                                                                            
origin  https://github.com/YOUR_USERNAME/port-scanner-lab.git (fetch)
origin  https://github.com/YOUR_USERNAME/port-scanner-lab.git (push)

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git init                                                                                                                                                 
Reinitialized existing Git repository in /home/kali/port-scanner-lab/.git/

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git add README.md                                                                                                                                        

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git commit -m "first commit"                                                                                                                             
On branch main
nothing to commit, working tree clean

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git branch -M main                                                                                                                                       

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git remote add origin https://github.com/jagadhish1004/port-scanner-Lab.git                                                                              
error: remote origin already exists.

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git push -u origin main                                                                                                                                  
Username for 'https://github.com': Jagadhish1004
Password for 'https://Jagadhish1004@github.com': 
remote: Invalid username or token. Password authentication is not supported for Git operations.
fatal: Authentication failed for 'https://github.com/YOUR_USERNAME/port-scanner-lab.git/'

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git remote set-url origin https://github.com/Jagadhish1004/port-scanner-lab.git

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git remote -v
origin  https://github.com/Jagadhish1004/port-scanner-lab.git (fetch)
origin  https://github.com/Jagadhish1004/port-scanner-lab.git (push)

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git push -u origin main                                                                                                                                  
Username for 'https://github.com': jagadhish1004                                    
Password for 'https://jagadhish1004@github.com': 
Enumerating objects: 11, done.
Counting objects: 100% (11/11), done.
Delta compression using up to 2 threads
Compressing objects: 100% (9/9), done.
Writing objects: 100% (11/11), 2.53 KiB | 2.53 MiB/s, done.
Total 11 (delta 0), reused 0 (delta 0), pack-reused 0 (from 0)
remote: This repository moved. Please use the new location:
remote:   https://github.com/jagadhish1004/port-scanner-Lab.git
To https://github.com/Jagadhish1004/port-scanner-lab.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ python3 src/port_scanner/port_scanner.py 127.0.0.1 --ports 1-200 --timeout 0.2 --limit 200                                                               
[i] Target: 127.0.0.1
[i] Scanning 200 ports (from 1-200, limited by --limit=200)
[i] Timeout per port: 0.2s
[i] Results:
  - OPEN: 80

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ https://github.com/jagadhish1004/port-scanner-lab.git
bash: https://github.com/jagadhish1004/port-scanner-lab.git: No such file or directory

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ nano src/port_scanner/port_scanner.py

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ nano src/port_scanner/port_scanner.py

┌──(kali㉿kali)-[~/port-scanner-lab]
└─$ git clone https://github.com/jagadhish1004/port-scanner-Lab.git
Cloning into 'port-scanner-Lab'...
remote: Enumerating objects: 11, done.
remote: Counting objects: 100% (11/11), done.
remote: Compressing objects: 100% (9/9), done.
remote: Total 11 (delta 0), reused 11 (delta 0), pack-reused 0 (from 0)
Receiving objects: 100% (11/11), done.

