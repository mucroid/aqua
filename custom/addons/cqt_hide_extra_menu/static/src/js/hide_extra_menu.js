/** @odoo-module **/
/* Imported the useful packages to hide Odoo's extra Menu's*/

import { registry } from "@web/core/registry";
import { UserMenu } from "@web/webclient/user_menu/user_menu";
import { patch } from "@web/core/utils/patch";

/* Added Patch to remove menu's */
patch(UserMenu.prototype, "cqt_hide_extra_menu", {
    setup() {
        /* Added standard patch super function code for add the logic*/
        this._super.apply(this, arguments);
        /* Added categories list */
        const user_menu_items = ["user_menuitems"];
        /* Added Inner Menu to remove from main categories*/
        const remove_inner_menu = ["documentation", "support", "shortcuts", "odoo_account"];

        user_menu_items.forEach(category => {
            remove_inner_menu.forEach(itemId => {
                registry.category(category).remove(itemId);
            });
        });
    },
});

