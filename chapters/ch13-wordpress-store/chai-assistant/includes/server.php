<?php
/**
 * One MCP server, at /wp-json/chai/mcp, with three tools.
 *
 * @package ChaiAssistant
 */

use WP\MCP\Core\McpAdapter;
use WP\MCP\Infrastructure\ErrorHandling\ErrorLogMcpErrorHandler;
use WP\MCP\Infrastructure\Observability\NullMcpObservabilityHandler;
use WP\MCP\Transport\HttpTransport;

defined( 'ABSPATH' ) || exit;

// The adapter's own server offers every public ability on the site. We want three.
add_filter( 'mcp_adapter_create_default_server', '__return_false' );
add_action( 'mcp_adapter_init', 'chai_assistant_create_server' );

/** Tell the adapter about our server. */
function chai_assistant_create_server( McpAdapter $adapter ): void {
	$adapter->create_server(
		'chai-assistant',
		'chai',
		'mcp',
		'Chai & Co. Assistant',
		'Look up orders and stock. Cancel an order after the person agrees.',
		'1.0.0',
		array( HttpTransport::class ),
		ErrorLogMcpErrorHandler::class,
		NullMcpObservabilityHandler::class,
		array(
			'chai-assistant/order-status',
			'chai-assistant/low-stock',
			chai_assistant_cancel_tool(),
		),
		array(),
		array(),
		static fn() => current_user_can( 'chai_view_shop' )
	);
}
