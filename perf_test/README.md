# Why do we need 
Load testing with tools like Locust is essential to ensure that your application can handle anticipated user traffic. It helps identify performance bottlenecks and scalability issues, allowing for proactive optimization. Additionally, it provides valuable insights into system behavior under stress, enabling improvements to enhance user experience and system reliability.
# docker-locust

https://docs.locust.io/en/stable/quickstart.html


## How to use

For example:
```
./locust_run.sh https://id-test.arelion.com
```
you will need to enter credentials for arelion portal:
USER
PASSWORD
CLIENT_SECRET

Then you need to `http://127.0.0.1:8089` in your browser.
Or if you run it on a remote server you need to open Firewall Rule  for port 8089 and your IP and then open in the browser `http://<remote-server-ip>:8089`
