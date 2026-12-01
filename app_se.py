193
194
195
196
197
198
199
200
201
202
203
204
205
206
207
208
209
210
211
212
213
214
215
216
217
218
219
220
221
222
223
224
225
226
227
228
229
230
231
232
233
234
235
236
237
238
239
240
241
242
243
244
245
246
247
248
249
250
251
252
253
254
255
256
257
258
259
260
261
262
263
264
265
266
267
268
269
270
271
272
273
274
275
276
277
278
279
280
281
282
283
284
285
286
287
288
289
290
291
292
293
294
295
296
297
298
299
300
301
302
303
304
305
306
307
308
309
310
311
312
313
314
    flour, water = flour_and_water(ingredients)
    if name in BREAD_NAMES:
        ingredients["Salt"] = flour * 0.02
    # Normalisera ALLA ingredienser efter saltjusteringen så batchvikten stämmer.
    total = sum(ingredients.values())
    if total <= 0 or any(v < 0 for v in ingredients.values()):
        raise ValueError("Ingrediensvikterna måste vara positiva.")
    result["ingredients"] = {k: v / total for k, v in ingredients.items()}
    # Mjölk/smör kräver en annan vattenberäkning; visa ingen falsk procentsats.
    result["hydration"] = 100 * water / flour if name in BREAD_NAMES else None
    return result


def batch_weights(recipe, total_kg):
    if total_kg <= 0:
        raise ValueError("Batchvikten måste vara större än noll.")
    return {k: total_kg * v for k, v in recipe["ingredients"].items()}


# --- SIDOMENY ---
st.sidebar.header("Produktionskalkylator")
selected_name = st.sidebar.selectbox("Välj Recept", list(recipes.keys()))
recipe = prepare_recipe(selected_name, recipes[selected_name])

units = st.sidebar.number_input("Antal Enheter", min_value=1, value=24)
target_weight = st.sidebar.number_input("Vikt per styck före gräddning (g)", min_value=1, value=recipe["default_weight"], key=f"weight_{selected_name}")

st.sidebar.divider()

# EKONOMI (ENBART SEK)
st.sidebar.header("Ekonomi (SEK)")
flour_price_sek = st.sidebar.number_input("Pris mjöl (kr/kg)", min_value=0.0, value=12.50)
selling_price_sek = st.sidebar.number_input("Försäljningspris (kr/st)", min_value=0.0, value=45.0)

# UTÖKAD SURDEGSGUIDE
with st.sidebar.expander("📖 SURDEGSGUIDE & SKÖTSEL"):
    st.markdown("""
    ### 1. Matning (Uppfriskning)
    Använd förhållandet **1:1:1** för dagligt bruk:
    * 50g Surdegsgrund
    * 50g Vetemjöl (gärna ekologiskt/stenmalt)
    * 50g Ljummet vatten (ca 25-28°C)
    
    ### 2. Tecken på beredskap
    * **Volym:** Den ska minst dubblas i storlek.
    * **Utseende:** Full av bubblor, även små på ytan.
    * **Doft:** Mild, syrlig och lite fruktig (ej som vinäger).
    * **Flyt-test:** En sked surdeg ska flyta i ett glas vatten.

    ### 3. Förvaring
    * **I bänk:** Mata var 24:e timme om du bakar dagligen.
    * **I kyl:** Om du bakar sällan. Mata den, låt stå framme 1-2h tills den börjar bubbla, ställ sedan i kyl. Håller ca 1 vecka innan den behöver matas igen.

    ### 4. Inför bakning
    Ta ut grunden från kylen 12h innan. Mata upp den i den mängd receptet kräver + lite extra för att spara. Den är oftast som bäst 4–8 timmar efter matning.
    """)

# --- BERÄKNINGAR ---
total_dough_kg = (units * target_weight) / 1000
weights = batch_weights(recipe, total_dough_kg)
total_flour_kg, total_water_kg = flour_and_water(weights)
flour_cost_sek = total_flour_kg * flour_price_sek
revenue_sek = units * selling_price_sek


# --- HUVUDDISPLAY ---
st.title("Chef Martino Bakkalkylator")
st.header(selected_name)

col_left, col_right = st.columns([3, 2])

with col_left:
    tab1, tab2, tab3 = st.tabs(["Produktionsblad", "Process", "Bagar-tips"])
    
    with tab1:
        st.subheader("Ingredienser & Vikt")
        st.write(f"Batch: {units} st × {target_weight} g före gräddning")
        if recipe["hydration"] is not None:
            st.write(f"**Hydrering: {recipe['hydration']:.1f}% | Salt: 2,0% av total mjölvikt**")
            st.caption("Mjöl och vatten i surdeg/poolish ingår. Fördegen antas vara 50/50 mjöl och vatten och utan salt.")
        else:
            st.caption("Vikten inkluderar fyllning, men inte äggstrykning och pärlsocker. Ingen hydrering anges för mjölk- och smördegen.")
        if selected_name == "Monde Multi Grain":
            st.caption("Vatten som fröna tar upp vid blötläggning ingår inte. Verklig degvikt efter blötläggning kan därför bli högre.")
        st.caption("Procentkolumnen visar andel av batchvikten, inte bagarprocent. Topping och extra olja ingår inte.")
        st.markdown("---")
        
        for ing, ratio in recipe["ingredients"].items():
            ing_weight = weights[ing]
            unit = "kg" if ing_weight >= 1 else "g"
            val = ing_weight if unit == "kg" else ing_weight * 1000
            
            r1, r2, r3 = st.columns([3, 2, 1])
            r1.write(ing)
            r2.write(f"**{val:.2f} {unit}**")
            r3.write(f"{ratio*100:.1f}%")
        
        st.markdown("---")
        st.metric("Total Batchvikt", f"{sum(weights.values()):.3f} kg")
        st.caption("Små avvikelser kan uppstå när de enskilda visade vikterna avrundas.")

    with tab2:
        st.subheader("Steg-för-steg Instruktioner")
        st.write(recipe["instructions"])
    with tab3:
        st.subheader("Professionella Tips")
        st.write(recipe["pro_tips"])

with col_right:
    st.subheader("Ekonomi")
    st.metric("Mjölkostnad (SEK)", f"{flour_cost_sek:,.2f} kr")
    
    st.divider()
    st.caption("Endast mjölet, inklusive mjöl i fördegen, är prissatt. Övriga råvaror, arbete och omkostnader saknas; vinst beräknas därför inte.")
    st.write(f"**Total Intäkt:** {revenue_sek:,.2f} kr")
    
    st.divider()
    st.info(f"Ugn: {recipe['bake_temp']} | Tid: {recipe['bake_time']}")
    st.info(f"Finish: {recipe['finish']}")

st.caption("Brödometer | 2026")
