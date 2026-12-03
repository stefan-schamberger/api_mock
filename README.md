## Deployment 

### Api Mock Service

Start the development server as
```
uv run fastapi dev --port 8088
```

Then open http://127.0.0.1:8088/api/my_path?my_x_arg=X&my_y_arg in the browser.

If the response is 404 with details like

```txt
"detail":"abce1c10494797697dae85b7add763c6.txt not found for {'my_x_arg': 'X', 'my_y_arg': '', '': 'my_path'}"
````

create a file with the same name

```sh
echo "Hello" > ./responses/abce1c10494797697dae85b7add763c6.txt
````

and reload the page.


### Turbo-Fieldfare Service

This runs the Gemma4 Model on your MacBook. It requires Apples XCode development tools.

Clone the [Turbo Fieldfare](https://github.com/drumih/turbo-fieldfare) repository and compile the service as

```sh
git clone https://github.com/drumih/turbo-fieldfare.git
cd turbo-fieldfare
swift build -c release --product TurboFieldfareServer
```

Start the service
```sh
.build/release/TurboFieldfareServer --model scratch/gemma4.gturbo --port 7000
```

You can now issue queries, eg.

```sh
curl http://127.0.0.1:8088/v1/chat/completions \
-H "Content-Type: application/json" \
-H "Authorization: Bearer my-secret-key" \
-d '{
      "model": "gemma-4-26b-a4b-it",
      "messages": [
      {
        "role": "user",
        "content": "Hello"
      }
    ]
  }'
```