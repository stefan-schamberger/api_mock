### Deployment 

Start the development server as
```
uv run fastapi dev --port 8088
```

Then open http://127.0.0.1:8088/api/my_path?my_x_arg=X&my_y_arg in the browser.

If the response is 404 with details like

```txt
"detail":"abce1c10494797697dae85b7add763c6.txt not found for {'my_x_arg': 'X', 'my_y_arg': '', '': 'my_path'}"}
````

create a file with the same name

```sh
echo "Hello" > ./responses/abce1c10494797697dae85b7add763c6.txt
````

and reload the page.