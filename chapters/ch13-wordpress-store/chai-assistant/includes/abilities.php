<?php
/**
 * What the assistant can do, described once for all of WordPress.
 *
 * @package ChaiAssistant
 */

defined( 'ABSPATH' ) || exit;

add_action( 'wp_abilities_api_categories_init', 'chai_assistant_register_category' );
add_action( 'wp_abilities_api_init', 'chai_assistant_register_abilities' );

/** Abilities must belong to a category, so ours comes first. */
function chai_assistant_register_category(): void {
	wp_register_ability_category(
		'chai-assistant',
		array(
			'label'       => __( 'Chai & Co. Assistant', 'chai-assistant' ),
			'description' => __( 'Small, safe jobs for the shop assistant.', 'chai-assistant' ),
		)
	);
}

/** Register the two abilities that only read. */
function chai_assistant_register_abilities(): void {
	wp_register_ability(
		'chai-assistant/order-status',
		array(
			'label'               => __( 'Order status', 'chai-assistant' ),
			'description'         => __( 'Look up the status, date and items of one order.', 'chai-assistant' ),
			'category'            => 'chai-assistant',
			'input_schema'        => chai_assistant_order_schema(),
			'permission_callback' => static fn() => current_user_can( 'chai_view_shop' ),
			'execute_callback'    => 'chai_assistant_order_status',
			'meta'                => array( 'annotations' => array( 'readonly' => true ) ),
		)
	);

	wp_register_ability(
		'chai-assistant/low-stock',
		array(
			'label'               => __( 'Low stock', 'chai-assistant' ),
			'description'         => __( 'List teas with this many packs or fewer left.', 'chai-assistant' ),
			'category'            => 'chai-assistant',
			'input_schema'        => array(
				'type'                 => 'object',
				'properties'           => array(
					'packs' => array(
						'type'    => 'integer',
						'minimum' => 0,
						'maximum' => 100,
					),
				),
				'required'             => array( 'packs' ),
				'additionalProperties' => false,
			),
			'permission_callback' => static fn() => current_user_can( 'chai_view_shop' ),
			'execute_callback'    => 'chai_assistant_low_stock',
			'meta'                => array( 'annotations' => array( 'readonly' => true ) ),
		)
	);
}

/** The input for anything that works on one order. */
function chai_assistant_order_schema(): array {
	return array(
		'type'                 => 'object',
		'properties'           => array(
			'order_id' => array(
				'type'        => 'integer',
				'minimum'     => 1,
				'description' => __( 'The order number, without the # sign.', 'chai-assistant' ),
			),
		),
		'required'             => array( 'order_id' ),
		'additionalProperties' => false,
	);
}

/** Return only what the assistant needs. No address, email or phone number. */
function chai_assistant_order_status( array $input ) {
	$order = wc_get_order( $input['order_id'] );
	if ( ! $order instanceof WC_Order ) {
		return new WP_Error( 'chai_no_order', __( 'There is no order with that number.', 'chai-assistant' ) );
	}

	$items = array();
	foreach ( $order->get_items() as $item ) {
		$items[] = $item->get_quantity() . ' x ' . $item->get_name();
	}

	return array(
		'order_id' => $order->get_id(),
		'status'   => $order->get_status(),
		'placed'   => $order->get_date_created()->date( 'Y-m-d' ),
		'items'    => $items,
	);
}

/** Find products that are nearly sold out. */
function chai_assistant_low_stock( array $input ): array {
	$low = array();
	foreach ( wc_get_products( array( 'limit' => 200, 'status' => 'publish', 'manage_stock' => true ) ) as $product ) {
		if ( $product->get_stock_quantity() <= $input['packs'] ) {
			$low[] = array(
				'tea'   => $product->get_name(),
				'packs' => $product->get_stock_quantity(),
			);
		}
	}
	return array( 'low_stock' => $low );
}
