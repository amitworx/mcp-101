<?php

declare(strict_types=1);

namespace Chai;

use Mcp\Schema\ToolAnnotations;
use Mcp\Server\Capability\Attribute\McpResource;
use Mcp\Server\Capability\Attribute\McpTool;
use Mcp\Server\Exception\ToolCallException;

final class OrderTools
{
    private const ORDERS = [
        '1042' => 'packed, leaves tomorrow',
        '1043' => 'delivered on Monday',
    ];

    /**
     * Look up the status of one Chai & Co. order.
     *
     * @param string $order_number The number on the customer's receipt, such as 1042
     */
    #[McpTool(name: 'order_status', annotations: new ToolAnnotations(readOnlyHint: true))]
    public function orderStatus(string $order_number): string
    {
        $number = ltrim(trim($order_number), '#');
        if (!isset(self::ORDERS[$number])) {
            throw new ToolCallException("No order found with number {$number}. Check it with the customer.");
        }

        return "Order {$number}: ".self::ORDERS[$number].'.';
    }

    /** The shop's returns policy. */
    #[McpResource(uri: 'shop://policies/returns', mimeType: 'text/plain')]
    public function returnsPolicy(): string
    {
        return 'Unopened tea can be returned within 14 days of delivery.';
    }
}
