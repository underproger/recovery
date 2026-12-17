# -*- coding: utf-8 -*-
# Custom duotone icon set for RECOVERY (48-unit grid).
# Strokes use currentColor; accent shapes are filled with ACC (lime) and stroked too.
# Markers: {A} = accent fill attrs on a shape, {F} = solid currentColor fill.

A = 'fill="{acc}"'
F = 'fill="currentColor" stroke="none"'

DI = {
    'glass': [
        f'<path {A} stroke="none" d="M14.6 22h18.8l-1.7 14.4a4 4 0 0 1-4 3.6h-7.4a4 4 0 0 1-4-3.6z"/>',
        '<path d="M12 9h24l-3.3 28.2A4 4 0 0 1 28.7 41h-9.4a4 4 0 0 1-4-3.8z"/>',
        '<path d="M14.5 22c3.2 2 6.3 2 9.5 0s6.3-2 9.5 0"/>',
        '<circle cx="21" cy="30" r="1.4"/><circle cx="27" cy="34" r="1.4"/>',
    ],
    'capsule': [
        '<g transform="rotate(-45 22 22)">',
        f'<path {A} d="M7 22a7.5 7.5 0 0 1 7.5-7.5H22v15h-7.5A7.5 7.5 0 0 1 7 22z"/>',
        '<rect x="7" y="14.5" width="30" height="15" rx="7.5"/><path d="M22 14.5v15"/></g>',
        '<circle cx="37" cy="37" r="6"/><path d="M33 41l8-8"/>',
    ],
    'dice': [
        f'<rect {A} x="21" y="6" width="20" height="20" rx="5" transform="rotate(14 31 16)"/>',
        f'<circle cx="28" cy="12.5" r="1.8" {F}/><circle cx="34" cy="20" r="1.8" {F}/>',
        '<rect x="7" y="19" width="22" height="22" rx="5.5"/>',
        f'<circle cx="12.6" cy="24.6" r="1.9" {F}/><circle cx="18" cy="30" r="1.9" {F}/><circle cx="23.4" cy="35.4" r="1.9" {F}/>',
    ],
    'family': [
        f'<path {A} d="M24 41s-8.5-5-10.2-10.3C12.6 27 14.8 23.5 18.3 23.5c2.4 0 4.1 1.3 5.7 3.3 1.6-2 3.3-3.3 5.7-3.3 3.5 0 5.7 3.5 4.5 7.2C32.5 36 24 41 24 41z"/>',
        '<circle cx="12" cy="11.5" r="4.5"/><circle cx="36" cy="11.5" r="4.5"/>',
        '<path d="M4 29c0-6.5 3.6-11 8-11 2.3 0 4.3 1.1 5.8 3M44 29c0-6.5-3.6-11-8-11-2.3 0-4.3 1.1-5.8 3"/>',
    ],
    'homevisit': [
        '<path d="M5 22L24 7l19 15"/><path d="M10 19v22h28V19"/>',
        f'<path {A} d="M21 22.5h6V27h4.5v6H27v4.5h-6V33h-4.5v-6H21z"/>',
    ],
    'drip': [
        f'<path {A} stroke="none" d="M15 16h16v8.5a8 8 0 0 1-16 0z"/>',
        '<path d="M15 6h16v18.5a8 8 0 0 1-16 0z"/><path d="M19 6V3h8v3"/>',
        '<path d="M19 11h3M19 16h3"/>',
        '<path d="M23 32.5V36c0 4 2.5 6 6 6h9"/>',
        f'<path {A} d="M39 33s-3 3.2-3 5.2a3 3 0 0 0 6 0c0-2-3-5.2-3-5.2z"/>',
    ],
    'detox': [
        f'<path {A} stroke="none" d="M11.6 30.5c4-2.6 8.2-2.6 12.4 0s8.4 2.6 12.4 0a12.5 12.5 0 0 1-24.8 0z"/>',
        '<path d="M24 5S11 19 11 28.5a13 13 0 0 0 26 0C37 19 24 5 24 5z"/>',
        '<path d="M11.6 30.5c4-2.6 8.2-2.6 12.4 0s8.4 2.6 12.4 0"/>',
        '<path d="M39 6v7M35.5 9.5h7"/>',
    ],
    'shield': [
        '<path d="M24 4l16 6v12c0 10-6.8 18.5-16 21-9.2-2.5-16-11-16-21V10z"/>',
        f'<path {A} stroke="none" d="M24 10.5l10 3.8v7.7c0 6.6-4.2 12.3-10 14.3-5.8-2-10-7.7-10-14.3v-7.7z"/>',
        '<path d="M18 23.5l4.5 4.5 8-8.5"/>',
    ],
    'bed': [
        '<path d="M5 38V12M5 30h38v8M43 38v-7a7 7 0 0 0-7-7H22v6"/>',
        f'<rect {A} x="9" y="21" width="10" height="7" rx="3.5"/>',
        f'<circle {A} cx="36" cy="11" r="7"/><path d="M36 7.5v7M32.5 11h7"/>',
    ],
    'bedclock': [
        '<path d="M5 38V12M5 30h38v8M43 38v-7a7 7 0 0 0-7-7H22v6"/>',
        f'<rect {A} x="9" y="21" width="10" height="7" rx="3.5"/>',
        f'<circle {A} cx="36" cy="11" r="7"/><path d="M36 7.5V11l2.6 2"/>',
    ],
    'head': [
        '<path d="M29 43v-6.5h5a3 3 0 0 0 3-3V28l3.5-1.2-3.5-6.3C37 12 31 6 23 6S8.5 12.5 8.5 20.5c0 5.6 2.6 10 7 12.3V43"/>',
        f'<path {A} d="M16.5 27c0-6 4.6-9.5 11-9.5 0 6-4.6 9.5-11 9.5z"/><path d="M16.5 27c2.6-2.7 5.2-4.7 8-6"/>',
    ],
    'stetho': [
        '<path d="M11 5v11a8 8 0 0 0 16 0V5M8 5h6M24 5h6"/>',
        '<path d="M19 24v5a9 9 0 0 0 18 0v-2.5"/>',
        f'<circle {A} cx="37" cy="21.5" r="5"/>',
    ],
    'chat': [
        f'<path {A} d="M21 5h18a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4h-1v5l-6-5H21a4 4 0 0 1-4-4V9a4 4 0 0 1 4-4z"/>',
        '<path d="M9 18h16a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4H16l-6 5v-5H9a4 4 0 0 1-4-4V22a4 4 0 0 1 4-4z"/>',
        f'<circle cx="12" cy="27" r="1.7" {F}/><circle cx="17" cy="27" r="1.7" {F}/><circle cx="22" cy="27" r="1.7" {F}/>',
    ],
    'group': [
        f'<circle {A} cx="24" cy="13" r="5.2"/>',
        '<circle cx="10" cy="19.5" r="3.8"/><circle cx="38" cy="19.5" r="3.8"/>',
        '<path d="M13.5 41c0-6.5 4.7-11.5 10.5-11.5S34.5 34.5 34.5 41"/>',
        '<path d="M3 35.5c0-4.6 3-8 7-8 1.8 0 3.4.7 4.6 1.8M45 35.5c0-4.6-3-8-7-8-1.8 0-3.4.7-4.6 1.8"/>',
    ],
    'sprout': [
        '<path d="M24 43V21"/>',
        f'<path {A} d="M24 27C14 27 8 21.5 8 12.5c9.5 0 16 5 16 14.5z"/>',
        '<path d="M24 21c0-9 5.5-15 16-15 0 9-6 15-16 15z"/><path d="M13 43h22"/>',
    ],
    'path': [
        '<path d="M6 42c9 0 9-8 17-8s10-8 15-11"/>',
        f'<circle cx="6" cy="42" r="2.6" {F}/>',
        f'<path d="M37 5v18"/><path {A} d="M37 6h9l-3 4.5 3 4.5h-9z"/>',
        '<path d="M12 30.5h.01M17 26h.01" stroke-width="3.4"/>',
    ],
    'clipboard': [
        '<rect x="9" y="8" width="30" height="35" rx="5"/>',
        f'<rect {A} x="17" y="4.5" width="14" height="7" rx="2.5"/>',
        '<path d="M16 21h16M16 28h16M16 35h9"/>',
    ],
    'gallery': [
        f'<path {A} stroke="none" d="M6 33.5l9-9.5 8 7 6-5 13 11v2a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4z"/>',
        '<rect x="5" y="9" width="38" height="30" rx="5"/>',
        '<path d="M6 33.5l9-9.5 8 7 6-5 13 11"/><circle cx="33" cy="18" r="3.5"/>',
    ],
    'review': [
        '<path d="M9 7h30a4 4 0 0 1 4 4v19a4 4 0 0 1-4 4H21l-9 7v-7H9a4 4 0 0 1-4-4V11a4 4 0 0 1 4-4z"/>',
        f'<path {A} d="M24 11.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8L24 24.8l-5.2 2.7 1-5.8-4.2-4.1 5.8-.8z"/>',
    ],
    'license': [
        '<path d="M10 4h19l9 9v14M10 4v38h14"/><path d="M29 4v9h9"/>',
        '<path d="M16 17h10M16 23h15M16 29h7"/>',
        f'<circle {A} cx="33" cy="33" r="6.5"/><path d="M29.5 38.5L28 45l5-2.2 5 2.2-1.5-6.5"/>',
    ],
    'pin': [
        '<path d="M24 44S10.5 32 10.5 22a13.5 13.5 0 0 1 27 0C37.5 32 24 44 24 44z"/>',
        f'<circle {A} cx="24" cy="22" r="5.5"/>',
    ],
    'doctor': [
        '<circle cx="24" cy="13.5" r="7.5"/>',
        '<path d="M9 43c0-8.5 6.7-15 15-15s15 6.5 15 15"/><path d="M19 29l5 6 5-6"/>',
        f'<circle {A} cx="33.5" cy="37" r="5.5"/><path d="M33.5 34.3v5.4M30.8 37h5.4"/>',
    ],
    'phone24': [
        '<path transform="translate(1 5) scale(1.6)" stroke-width="1.25" d="M6.6 3.5l2.6.4 1.3 3.9-1.9 1.4a11 11 0 0 0 6.2 6.2l1.4-1.9 3.9 1.3.4 2.6a2 2 0 0 1-2 2.1A16.6 16.6 0 0 1 4.5 5.5a2 2 0 0 1 2.1-2z"/>',
        f'<circle {A} cx="36" cy="12" r="8"/><path d="M36 7.8V12l2.9 1.9"/>',
    ],
    'eye': [
        '<path d="M4 24s7.5-12.5 20-12.5S44 24 44 24s-7.5 12.5-20 12.5S4 24 4 24z"/>',
        f'<circle {A} cx="24" cy="24" r="6.5"/>',
        '<path d="M9 41L39 7"/>',
    ],
    'tree': [
        f'<path {A} d="M24 5c-7.5 0-12 5.6-12 11.5 0 2 .5 3.7 1.4 5.1A8 8 0 0 0 19 35h10a8 8 0 0 0 5.6-13.4c.9-1.4 1.4-3.1 1.4-5.1C36 10.6 31.5 5 24 5z"/>',
        '<path d="M24 43V25M24 31l-5-4M24 28.5l4.5-3.5M13 43h22"/>',
    ],
    'target': [
        '<circle cx="22" cy="26" r="17"/>',
        f'<circle {A} cx="22" cy="26" r="10"/>',
        f'<circle cx="22" cy="26" r="3" {F}/>',
        '<path d="M22 26L40 8M33 8h7v7"/>',
    ],
    'house': [
        '<path d="M6 21L24 7l18 14v22H6z"/>',
        f'<rect {A} x="19" y="27" width="10" height="16" rx="2"/>',
        '<rect x="11" y="24" width="5" height="5" rx="1"/><rect x="32" y="24" width="5" height="5" rx="1"/>',
    ],
    'plate': [
        '<circle cx="29" cy="26" r="14"/>',
        f'<circle {A} cx="29" cy="26" r="8"/>',
        '<path d="M6 6v9a4 4 0 0 0 8 0V6M10 6v9M10 19v23"/>',
    ],
    'nobottle': [
        '<path d="M20 4h8v8l3.5 5.5V40a4 4 0 0 1-4 4h-7a4 4 0 0 1-4-4V17.5L20 12z"/>',
        f'<rect {A} x="16.5" y="24" width="15" height="10" rx="1.5"/>',
        '<path d="M7 42L41 8"/>',
    ],
    'heart': [
        f'<path {A} d="M24 28s-9-5.3-10.8-10.8C11.9 13.6 14.2 10 18 10c2.6 0 4.4 1.4 6 3.5 1.6-2.1 3.4-3.5 6-3.5 3.8 0 6.1 3.6 4.8 7.2C33 22.7 24 28 24 28z"/>',
        '<path d="M5 33h7.5l7.5 3.5h7a3 3 0 0 0 0-6h-6M5 42.5h17L39 34a3 3 0 0 0-2.8-5.2L28 32.5"/>',
    ],
}


def dicon(name, size=40, acc='#C5E07A', sw=2):
    body = ''.join(DI[name]).replace('{acc}', acc)
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="flex: none">{body}</svg>')
