<?php

declare(strict_types=1);

use Mcp\Server\Transport\StdioTransport;

$server = require __DIR__.'/src/build.php';

exit($server->run(new StdioTransport()));
