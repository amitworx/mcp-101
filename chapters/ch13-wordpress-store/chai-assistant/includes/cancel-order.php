<?php
/**
 * Cancelling an order, with a person's approval first.
 *
 * @package ChaiAssistant
 */

use WP\MCP\Domain\Tools\McpInputRequired;
use WP\MCP\Domain\Tools\McpTool;
use WP\MCP\Domain\Tools\McpToolCallContext;

defined( 'ABSPATH' ) || exit;

/** Describe the tool. Its handler gets the arguments, and a context that holds any answer. */
function chai_assistant_cancel_tool() {
	return McpTool::fromArray(
		array(
			'name'        => 'cancel-order',
			'description' => 'Cancel an order that is still being processed. The person is asked first.',
			'inputSchema' => chai_assistant_order_schema(),
			'annotations' => array( 'readOnlyHint' => false, 'destructiveHint' => true ),
			'permission'  => static fn() => current_user_can( 'chai_cancel_orders' ),
			'handler'     => 'chai_assistant_cancel_order',
		)
	);
}

/** Runs twice: once to ask, and again when the answer comes back. */
function chai_assistant_cancel_order( array $args, McpToolCallContext $context ) {
	$order = wc_get_order( absint( $args['order_id'] ?? 0 ) );
	if ( ! $order instanceof WC_Order || 'processing' !== $order->get_status() ) {
		return new WP_Error( 'chai_cannot_cancel', 'Only an order that is being processed can be cancelled.' );
	}

	$ticket = $context->request_state();
	if ( null === $ticket ) {
		return chai_assistant_ask_first( $order, $context );
	}

	$expected = get_current_user_id() . ':' . $order->get_id();
	$key      = 'chai_cancel_' . md5( $ticket );
	if ( get_transient( $key ) !== $expected || ! delete_transient( $key ) ) {
		return new WP_Error( 'chai_bad_ticket', 'This approval has expired or was already used. Please start again.' );
	}

	$answer = $context->input_responses()->confirm ?? null;
	if ( 'accept' !== ( $answer->action ?? '' ) || true !== ( $answer->content->cancel ?? null ) ) {
		return array( 'result' => 'The person said no. Nothing was changed.' );
	}

	$order->update_status( 'cancelled', 'Cancelled through the assistant, after approval.' );
	return array( 'result' => 'Order ' . $order->get_id() . ' is cancelled.' );
}

/** Hand back a question instead of a result, with a ticket that works once. */
function chai_assistant_ask_first( WC_Order $order, McpToolCallContext $context ) {
	if ( ! $context->client_supports_elicitation() ) {
		return new WP_Error( 'chai_cannot_ask', 'This app cannot ask for approval, so nothing was changed.' );
	}

	$ticket = bin2hex( random_bytes( 16 ) );
	$owner  = get_current_user_id() . ':' . $order->get_id();
	set_transient( 'chai_cancel_' . md5( $ticket ), $owner, 10 * MINUTE_IN_SECONDS );

	$total    = html_entity_decode( wp_strip_all_tags( $order->get_formatted_order_total() ) );
	$question = array(
		'method' => 'elicitation/create',
		'params' => array(
			'message'         => "Cancel order {$order->get_id()} ({$total})?",
			'requestedSchema' => array(
				'type'       => 'object',
				'properties' => array(
					'cancel' => array( 'type' => 'boolean', 'title' => 'Cancel this order' ),
				),
				'required'   => array( 'cancel' ),
			),
		),
	);
	return new McpInputRequired( array( 'confirm' => $question ), $ticket );
}
