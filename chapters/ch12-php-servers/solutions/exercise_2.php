<?php

/* Exercise 2: a tool whose choices come from an enum. */

declare(strict_types=1);

require __DIR__.'/../vendor/autoload.php';

use Mcp\Server\Server;
use Mcp\Server\Transport\StdioTransport;

enum Tea: string
{
    case MasalaChai = 'masala chai';
    case Sencha = 'sencha';
}

$server = Server::builder()
    ->setServerInfo('Exercise 2', '1.0.0')
    ->addTool(
        handler: fn (Tea $tea): string => match ($tea) {
            Tea::MasalaChai => 'Simmer in milk and water for 5 minutes.',
            Tea::Sencha => 'Use water at 75 °C and steep for 2 minutes.',
        },
        name: 'brewing_guide',
        description: 'Say how to brew one tea.',
    )
    ->build();

exit($server->run(new StdioTransport()));
