-- Made-up example data for testing and the demo. Run schema.sql first

USE servicehub;

INSERT INTO customers (company_name, contact_email, contact_phone, site_address, support_plan) VALUES
('Acme Dental', 'office@acmedental.example', '0161 555 0101', '3 Oak Road, Salford M6 8BT', 'Business'),
('Bolton Builders', 'admin@boltonbuilders.example', '01204 555 0102', 'Unit 7, Mill Lane, Bolton BL1 2EH', 'Essential'),
('Carter & Co Solicitors', 'it@carterco.example', '0161 555 0103', '14 King Street, Manchester M2 4LQ', 'Business Plus');

-- One user for each role. Passwords are only stored as hashes
INSERT INTO users (customer_id, full_name, email, password_hash, role) VALUES
(1, 'Jo Carter', 'customer@netheret.com', 'scrypt:32768:8:1$y026LMitqHTCUFGQ$310a10afc661dbe516c385fbbb3f94ee6d6c8d0a48fdbcb983701b2101eef36e16aa3f2d80e6533405f99a4c3c25bd52075ca65c636387c8fd44f9834a8920e7', 'customer'),
(NULL, 'Priya Shah', 'tier1@netheret.com', 'scrypt:32768:8:1$y026LMitqHTCUFGQ$310a10afc661dbe516c385fbbb3f94ee6d6c8d0a48fdbcb983701b2101eef36e16aa3f2d80e6533405f99a4c3c25bd52075ca65c636387c8fd44f9834a8920e7', 'tier1'),
(NULL, 'Sam Okafor', 'tier2@netheret.com', 'scrypt:32768:8:1$y026LMitqHTCUFGQ$310a10afc661dbe516c385fbbb3f94ee6d6c8d0a48fdbcb983701b2101eef36e16aa3f2d80e6533405f99a4c3c25bd52075ca65c636387c8fd44f9834a8920e7', 'tier2'),
(NULL, 'Daniel Owen', 'tier3@netheret.com', 'scrypt:32768:8:1$y026LMitqHTCUFGQ$310a10afc661dbe516c385fbbb3f94ee6d6c8d0a48fdbcb983701b2101eef36e16aa3f2d80e6533405f99a4c3c25bd52075ca65c636387c8fd44f9834a8920e7', 'tier3'),
(NULL, 'Helen Price', 'manager@netheret.com', 'scrypt:32768:8:1$y026LMitqHTCUFGQ$310a10afc661dbe516c385fbbb3f94ee6d6c8d0a48fdbcb983701b2101eef36e16aa3f2d80e6533405f99a4c3c25bd52075ca65c636387c8fd44f9834a8920e7', 'manager'),
(NULL, 'Alex Morgan', 'admin@netheret.com', 'scrypt:32768:8:1$y026LMitqHTCUFGQ$310a10afc661dbe516c385fbbb3f94ee6d6c8d0a48fdbcb983701b2101eef36e16aa3f2d80e6533405f99a4c3c25bd52075ca65c636387c8fd44f9834a8920e7', 'admin');

INSERT INTO tickets (ticket_ref, customer_id, assigned_to, title, description, category, priority, status, tier, sla_due_at) VALUES
('NET-00001', 1, 2, 'Printer offline', 'The reception printer shows offline on every PC and nothing will print.', 'Printer', 'High', 'New', 1, '2026-12-15 13:00:00'),
('NET-00002', 2, 3, 'Email not syncing', 'Email on the site phones stopped syncing on Monday; the office PCs are fine.', 'Email', 'Medium', 'In progress', 2, '2026-12-16 17:00:00'),
('NET-00003', 1, 2, 'New starter needs an account', 'A new dental nurse starts next week and needs a log in and an email address.', 'Accounts', 'Low', 'New', 1, '2026-12-18 17:00:00'),
('NET-00004', 3, 4, 'Server room switch failing', 'The switch in the server room keeps dropping connections and the lights are flashing amber.', 'Network', 'High', 'Scheduled', 3, '2026-12-15 12:00:00');

-- \n starts a new line, and each line is one step
INSERT INTO kb_articles (author_id, title, category, steps, approved) VALUES
(3, 'Reset a user''s password', 'Accounts', 'Check who is asking: call them back on the phone number we have for them.\nOpen the admin portal and search for their email address.\nChoose Reset password and give them the temporary password by phone.\nAsk them to log in and choose a new password.', TRUE),
(3, 'Printer shows offline', 'Printer', 'Check the printer is switched on and has paper.\nCheck the cable or Wi-Fi connection on the printer.\nRestart the print spooler on the PC.\nRemove the printer from the PC and add it again.', TRUE),
(4, 'Email not syncing on phone', 'Email', 'Check the phone is online by opening a website.\nCheck the email password has not changed or expired.\nCheck the server settings on the phone.\nRemove the email account from the phone and add it again.', TRUE);

INSERT INTO jobs (ticket_id, engineer_id, start_time, end_time, task, bring) VALUES
(4, 4, '2026-12-15 09:00:00', '2026-12-15 11:00:00', 'Replace failing server room switch', 'Spare 24-port switch, patch cables'),
(1, 4, '2026-12-15 11:30:00', '2026-12-15 12:30:00', 'Printer offline after remote fixes failed', 'USB cable, printer drivers on USB stick'),
(2, 4, '2026-12-15 14:00:00', '2026-12-15 15:00:00', 'Set up email on site phones', 'Account details sheet');
