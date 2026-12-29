let
    Source = Csv.Document(File.Contents("C:\CHANGE_ME\Data\Processed\customer_risk_scores.csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source,[PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers,{{"customer_id",type text},{"tenure_months",Int64.Type},{"monthly_charges",Currency.Type},{"total_charges",Currency.Type},{"cltv",Int64.Type},{"churn_value",Int64.Type},{"predicted_churn",Int64.Type},{"latitude",type number},{"longitude",type number},{"churn_probability",type number}},"en-US"),
    Checked = if Table.RowCount(Typed) <> List.Count(List.Distinct(Typed[customer_id])) then error "Duplicate customer ID" else Typed
in
    Checked
