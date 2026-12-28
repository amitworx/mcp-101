<?php
/**
 * A role that can do what the assistant needs, and nothing else.
 *
 * @package ChaiAssistant
 */

defined( 'ABSPATH' ) || exit;

/** Runs when the plugin is activated. */
function chai_assistant_add_role(): void {
	add_role(
		'chai_assistant',
		__( 'Shop Assistant (AI)', 'chai-assistant' ),
		array(
			'read'                => true,
			'chai_view_shop'      => true,
			'chai_cancel_orders'  => true,
		)
	);
}

/** Runs when the plugin is deactivated. */
function chai_assistant_remove_role(): void {
	remove_role( 'chai_assistant' );
}
