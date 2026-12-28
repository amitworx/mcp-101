# Chapter 12: exercise answers

1. **`delivery_days` in PHP.** Add this method to `OrderTools`:

   ```php
   /**
    * Say how many days a delivery takes to one city.
    *
    * @param string $city A city name, such as Jaipur
    */
   #[McpTool(name: 'delivery_days', annotations: new ToolAnnotations(readOnlyHint: true))]
   public function deliveryDays(string $city): string
   {
       $days = ['jaipur' => 1, 'delhi' => 2, 'chennai' => 4];
       $key = strtolower(trim($city));
       if (!isset($days[$key])) {
           throw new ToolCallException("We don't deliver to {$city} yet. Cities: ".implode(', ', array_keys($days)).'.');
       }

       return "Delivery to {$city} takes about {$days[$key]} day".($days[$key] > 1 ? 's' : '').'.';
   }
   ```

2. **Choices from an enum.** See `exercise_2.php`. The schema lists `"enum": ["masala chai", "sencha"]`, so the model sees exactly which values are allowed.
3. **Every request gets a 403.** The middleware is doing its job: it doesn't know your host name. Keep it, and add the name to its list of allowed hosts:

   ```php
   use Mcp\Server\Transport\Http\Middleware\DnsRebindingProtectionMiddleware;

   new DnsRebindingProtectionMiddleware(allowedHosts: ['mcp.example.com'], responseFactory: $factory, streamFactory: $factory)
   ```

   Pass it in the transport's `middleware` list. That list replaces the SDK's own, so if web pages on other sites call your server, add `CorsMiddleware` to it too.
