# Microsoft Edge on ARM! [^info]
This project is simply to make an installer that uses an x86_64 .deb and installs Edge. **This project is intended for Debian and has not been tested anywhere else!**

Using Microsoft Edge on my Raspberry Pi (arm64, not x86_64):
![Using Edge on a Pi](pictures/msedge-example.png)
## Install
First, let's decide what to run. Do we use `install.py` or `install-noprompt.py`? Here's the difference:

|  | install.py | install-noprompt.py |
|--|------------|---------|
| Installs to PATH | If in repo | No |
| Asks for .deb | Requires python path/to/.deb | Uses prompt |
| Asks for icon file | Yes | Yes |
| Has confirmations | Yes | No |

If you want to add Edge to PATH, use `install.py` along with the entire repository. Everything else depends on what you like.
## Uninstall
Same as install, let's see the difference:
|  | uninstall.py | uninstall-noprompt.py |
|--|------------|---------|
| Uninstalls from PATH | Yes | Yes |
| Has confirmations | Yes | No |

So, it's really about which is faster to you.



[^info]: This is not affiliated with Microsoft in any way. x86_64 version of Edge is available at: [https://microsoft.com/edge](https://microsoft.com/edge)
