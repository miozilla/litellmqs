# Set your virtual key
$apiKey = "sk-<your-virtual-key>"

# Define headers
$headers = @{
    "Authorization" = "Bearer $apiKey"
    "Content-Type"  = "application/json"
}

# Define body
$body = @{
    model    = "gpt-5.5"
    messages = @(
        @{
            role    = "user"
            content = "Say hello in five words."
        }
    )
} | ConvertTo-Json -Depth 3

# Send request
$response = Invoke-RestMethod `
    -Uri "http://localhost:4000/v1/chat/completions" `
    -Method Post `
    -Headers $headers `
    -Body $body

# Print response
$response
