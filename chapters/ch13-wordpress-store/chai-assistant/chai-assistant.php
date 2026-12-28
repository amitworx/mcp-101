<?php
/**
 * Plugin Name:       Chai & Co. Assistant
 * Description:       A small, careful MCP server for a WooCommerce shop. From the book MCP for Web Developers.
 * Version:           1.0.0
 * Requires at least: 6.9
 * Requires PHP:      8.0
 * Requires Plugins:  woocommerce, mcp-adapter
 * License:           GPL-2.0-or-later
 * License URI:       https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain:       chai-assistant
 *
 * @package ChaiAssistant
 */

defined( 'ABSPATH' ) || exit;

require_once __DIR__ . '/includes/roles.php';
require_once __DIR__ . '/includes/abilities.php';
require_once __DIR__ . '/includes/cancel-order.php';
require_once __DIR__ . '/includes/server.php';

register_activation_hook( __FILE__, 'chai_assistant_add_role' );
register_deactivation_hook( __FILE__, 'chai_assistant_remove_role' );
