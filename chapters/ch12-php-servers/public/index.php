<?php

declare(strict_types=1);

use Mcp\Server\Transport\StreamableHttpTransport;
use Nyholm\Psr7\Factory\Psr17Factory;
use Nyholm\Psr7Server\ServerRequestCreator;

$server = require __DIR__.'/../src/build.php';

$factory = new Psr17Factory();
$creator = new ServerRequestCreator($factory, $factory, $factory, $factory);
$transport = new StreamableHttpTransport($creator->fromGlobals(), $factory, $factory);
$response = $server->run($transport);

http_response_code($response->getStatusCode());
foreach ($response->getHeaders() as $name => $values) {
    foreach ($values as $value) {
        header("{$name}: {$value}", replace: false);
    }
}
echo $response->getBody();
