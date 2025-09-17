sudo docker build --no-cache -t ssti-lab-ctf .
sudo docker run --rm -it -p 5000:5000 ssti-lab-ctf


http://localhost:5000/?user=Jan&greeting={{ user }}


This application uses Flask with Jinja2 templates.

Your input is reflected inside a template.
Try to exploit the template rendering engine to execute code
and read the contents of the file: /app/flag.txt

Happy hacking!


find payload to read /app/flag.txt

