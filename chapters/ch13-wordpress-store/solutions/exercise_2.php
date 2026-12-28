<?php
/**
 * Exercise 2: how many orders came in today?
 *
 * Copy this into chai-assistant/includes/, require it from chai-assistant.php,
 * and add 'chai-assistant/orders-today' to the list in server.php.
 *
 * @package ChaiAssistant
 */

defined( 'ABSPATH' ) || exit;

add_action(
	'wp_abilities_api_init',
	static function (): void {
		wp_register_ability(
			'chai-assistant/orders-today',
			array(
				'label'               => __( 'Orders today', 'chai-assistant' ),
				'description'         => __( 'Count the orders placed today, by status.', 'chai-assistant' ),
				'category'            => 'chai-assistant',
				'permission_callback' => static fn() => current_user_can( 'chai_view_shop' ),
				'execute_callback'    => 'chai_assistant_orders_today',
				'meta'                => array( 'annotations' => array( 'readonly' => true ) ),
			)
		);
	}
);

/** Counts only. The model doesn't need to know who ordered. */
function chai_assistant_orders_today(): array {
	$orders = wc_get_orders(
		array(
			'limit'        => -1,
			'type'         => 'shop_order',
			'date_created' => '>=' . ( new DateTimeImmutable( 'today', wp_timezone() ) )->getTimestamp(),
		)
	);

	$counts = array();
	foreach ( $orders as $order ) {
		$status            = $order->get_status();
		$counts[ $status ] = ( $counts[ $status ] ?? 0 ) + 1;
	}
	return array( 'total' => count( $orders ), 'by_status' => (object) $counts );
}
