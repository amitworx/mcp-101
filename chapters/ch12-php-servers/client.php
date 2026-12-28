<?php

declare(strict_types=1);

require __DIR__.'/vendor/autoload.php';

use Mcp\Client\Client;
use Mcp\Client\Transport\StdioTransport;

$client = Client::builder()->setClientInfo('chai-php-client', '1.0.0')->build();
$client->connect(new StdioTransport('php', [__DIR__.'/server.php']));

foreach (['1042', '9999'] as $number) {
    $result = $client->callTool('order_status', ['order_number' => $number]);
    echo $result->isError ? 'Problem: ' : 'Answer: ', $result->content[0]->text, PHP_EOL;
}

$client->disconnect();
