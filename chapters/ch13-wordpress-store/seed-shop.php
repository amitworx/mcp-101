<?php
/**
 * Fill an empty test shop: three teas, two orders and one assistant user.
 * Run it on a test site only: wp eval-file seed-shop.php
 */

foreach ( array( 'Masala chai' => array( 240, 40 ), 'Sencha' => array( 320, 3 ), 'Chamomile' => array( 280, 0 ) ) as $name => list( $price, $packs ) ) {
	$product = new WC_Product_Simple();
	$product->set_name( $name );
	$product->set_regular_price( (string) $price );
	$product->set_manage_stock( true );
	$product->set_stock_quantity( $packs );
	$product->save();
	$teas[ $name ] = $product;
}

foreach ( array( 'processing' => 'Masala chai', 'completed' => 'Sencha' ) as $status => $tea ) {
	$order = wc_create_order();
	$order->add_product( $teas[ $tea ], 2 );
	$order->set_billing_first_name( 'Asha' );
	$order->set_billing_email( 'asha@example.com' );
	$order->calculate_totals();
	$order->update_status( $status );
	WP_CLI::log( "Order {$order->get_id()}: {$status}" );
}

$user_id             = wp_create_user( 'chai-assistant', wp_generate_password( 24 ), 'assistant@example.com' );
$user                = new WP_User( $user_id );
$user->set_role( 'chai_assistant' );
list( $password )    = WP_Application_Passwords::create_new_application_password( $user_id, array( 'name' => 'Book test' ) );
WP_CLI::log( 'User: chai-assistant' );
WP_CLI::log( 'Application password: ' . WP_Application_Passwords::chunk_password( $password ) );
