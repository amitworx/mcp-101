<?php

declare(strict_types=1);

require __DIR__.'/../vendor/autoload.php';

use Mcp\Server\Server;

// Both server.php and public/index.php use this, so the two always offer the same tools.
return Server::builder()
    ->setServerInfo('Chai & Co. (PHP)', '1.0.0')
    ->setInstructions('Use order_status when someone asks where an order is.')
    ->setDiscovery(__DIR__, ['tools'])
    ->build();
