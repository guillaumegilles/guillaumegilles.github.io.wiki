---
title: "FreeRDP"
---

## Installation

  ```sh
  $ sudo apt install freerdp2-x11
  ```

## Connection to [RDP](../rdp.qmd) Session

We can first try to form an RDP session with the target by not providing any
additional information for any switches other than the target IP address.
This will make the script use your own username as the login username for the
RDP session, thus testing guest login capabilities.

  ```sh
  $ xfreerdp /v:{target_IP}
  ```

As we can see from the output below, our own username is not accepted for the
RDP session login mechanism. We can try a myriad of other default accounts,
such as `user`, `admin`, `Administrator`, and so on. In reality, this would
be a time-consuming process. However, for the sake of RDP exploration, let us
attempt logging in with the `Administrator` user.

  ```sh
  $ xfreerdp /v:{target_IP} /cert:ignore /u:Administrator
  ```

- `/cert:ignore`: Specifies to the scrips that all security certificate usage
should be ignored.
- `/u:Administrator`: Specifies the login username to be "Administrator".


