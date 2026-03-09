Controls the display of tables.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesTableStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class TableStyle : StyleBase
```

#### VB

```
Public NotInheritable Class TableStyle
	Inherits StyleBase
```

#### C++

```
public ref class TableStyle sealed : public StyleBase
```

The TableStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [BorderDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0014b515-f573-5ba8-0617-0c0b1b70b2ba.htm) | **Obsolete.**  Gets the AeccDisplayStyle object that specifies Model display settings such as layer and linetype for the graphic line that forms a boundary around the outside of table. |
|  | [BorderDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7bf1e96c-47f1-0fd6-864f-2d3a95f4b292.htm) | **Obsolete.**  Gets the AeccDisplayStyle object that specifies Plan display settings such as layer and linetype for the graphic line that forms a boundary around the outside of table. |
|  | [ColumnStyles](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dbaa1c73-c69e-7622-7763-6ed33cb1986c.htm) | Gets the ColumnStyles collection of styles defining column width and value properties. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DataAreaFillDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dd426415-a528-3de1-c178-dda8c437c4e3.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the solid hatch pattern that serves as background fill for all data rows. |
|  | [DataAreaFillDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/997e07b0-e071-f939-ddd6-f70b57c4c70e.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the solid hatch pattern that serves as background fill for all data rows. |
|  | [DataDividerDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/20cb0041-aeb1-7007-4fed-e629afd10c8b.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the vertical graphic line that separates columns. |
|  | [DataDividerDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d5bb46fd-a331-f247-b942-0a497b421a92.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the vertical graphic line that separates columns. |
|  | [DataSeparatorDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7fb43687-6cf8-947f-2c7e-af31219ced45.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the horizontal graphic line that separates data rows. |
|  | [DataSeparatorDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/53bf7307-fdd7-e3b8-78e7-64be0489f104.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the horizontal graphic line that separates data rows. |
|  | [DataTextDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b60508aa-431a-b165-9a9c-4cc1e2281157.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the all text in data rows of table. |
|  | [DataTextDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e90b7d1c-9596-195b-ee0e-523f58fca58c.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the all text in data rows of table. |
|  | [DataTextHeight](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/73d7a0dc-e63f-f73c-bfc7-5193797baa92.htm) | Gets or sets the height for row data text. |
|  | [DataTextStyle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/474a2fc1-b150-43c0-438c-0fc69c1762cc.htm) | Gets or sets the text style for the row data from the available AutoCAD text styles defined in the current drawing. |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [EnableWordWrapping](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e380414d-cc90-a4a8-570f-a35c2a8d1f1a.htm) | Gets or sets the boolean value that determines whether to force text to fit within the specified width of the column boundary by wrapping text to display as multiple lines as necessary. |
|  | [HeaderAreaFillDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0e0e3715-fdd6-9d28-9920-1ebdd5659711.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the solid hatch pattern that serves as background fill for the column heading areas. |
|  | [HeaderAreaFillDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f2fba868-3a34-f5cf-16bf-0be8f15d4cf7.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the solid hatch pattern that serves as background fill for the column heading areas. |
|  | [HeaderSeparatorDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/aca12313-93a5-a39d-aa59-cf466c202b2a.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the horizontal graphic line that separates column headings from data rows. |
|  | [HeaderSeparatorDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dfcffcdf-3529-259c-0c77-0fb78578ac2f.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the horizontal graphic line that separates column headings from data rows. |
|  | [HeaderTextDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/48ff1938-faca-7e69-d293-42c1c5a616a6.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the column names in second row of table. |
|  | [HeaderTextDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/90d72bd7-234f-5d9b-e1de-b294dadfef0e.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the column names in second row of table. |
|  | [HeaderTextHeight](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d3152f57-d5c2-8a8e-923f-92c3c86f1efd.htm) | Gets or sets the height for column headings text. |
|  | [HeaderTextStyle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e0eb1321-133f-2022-166f-46cb3065b9d2.htm) | Gets or sets the text style for the column headings from the available AutoCAD text styles defined in the current drawing. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [MaintainViewOrientation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5f32543d-ff41-0755-ad8c-03ff8e528425.htm) | Gets or sets the boolean value that determines whether to realign the table to the view (screen) direction regardless of User Coordinate System or twist settings. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [RepeatHeaderInSplitTables](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1f6de3ef-ab36-cd2f-15a7-6447e0472dc3.htm) | Gets or sets the boolean value that determines whether to show the column headers when displaying split tables. |
|  | [RepeatTitleInSplitTables](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/014ec668-4d3c-483d-bfbc-ef6928fe2036.htm) | Gets or sets the boolean value that determines whether to show the title header when displaying split tables. |
|  | [SortData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/59e1a8f9-4a9a-675c-3f6c-ccc71458982a.htm) | Gets or sets the boolean value that specifies whether to enable the table style data sorting option. |
|  | [SortingColumn](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c8feaa16-72df-7517-5dac-ce8f35db14ff.htm) | Gets or sets the column that determines whether to organize drawing information for clear and quick reference. |
|  | [SortingOrder](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4d3d5679-30cf-7f9b-35f5-a422b324ad60.htm) | Gets or sets the AeccTableSortingOrderType enum value that specifies the table style sort order as either ascending or descending. |
|  | [TableType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/723fc28d-3e3d-bf72-92bf-de994b91f8f4.htm) | Gets the type of feature to which this table style applies. |
|  | [Title](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ef3c5f81-46d1-b3ee-952b-989ce6282411.htm) | Gets or sets the title that displays as the first row of a table. |
|  | [TitleAreaFillDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bcd67a03-1949-76a8-b427-87b7c745a36a.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the solid hatch pattern that serves as background fill for the table title area. |
|  | [TitleAreaFillDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e270c793-7131-012c-5851-f7ab49d6d02e.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the solid hatch pattern that serves as background fill for the table title area. |
|  | [TitleJustification](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/acc3a354-d08b-cfd3-01e6-a72ab99e8455.htm) | Gets or sets the justification of the title that displays as the first row of a table. |
|  | [TitleSeparatorDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/664be69d-dc21-68ac-14e5-e272c3c21a21.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the horizontal graphic line that separates title from column headings. |
|  | [TitleSeparatorDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3072a23f-2850-cd42-edf6-2c4160d003ee.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the horizontal graphic line that separates title from column headings. |
|  | [TitleTextDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ad6feebb-35fe-2f75-72c6-d64c685c9d5e.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Model display properties for the table name in first row of table. |
|  | [TitleTextDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0f481c7b-d4c4-9590-21a8-30c0ba1be3fd.htm) | **Obsolete.**  Gets the AeccDisplayStyle that specifies Plan display properties for the table name in first row of table. |
|  | [TitleTextHeight](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4b1a5316-99e8-d891-2083-ecaf18c50a47.htm) | The text height of the table title. |
|  | [TitleTextStyle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/97c12711-46a1-74a4-83a9-9fbcb8cad0aa.htm) | Gets or sets the text style for the title text from the available AutoCAD text styles defined in the current drawing. |
|  | [TitleUnformatted](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/db50959a-0162-9c94-0130-4c06a4aad365.htm) | Gets the unformatted table title string. |
|  | [TransposeSectionViewTable](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/483ec0d7-05a7-895b-6f4d-cd21558dbb7e.htm) | Gets or sets the boolean value that determines whether to transpose the section view table. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/37e1bb4e-751a-2fde-e58b-f74d88c41495.htm) | Gets the DisplayStyle object that specifies model display properties. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/715bfe13-b768-3971-444e-a117eacd7c65.htm) | Gets the DisplayStyle object that specifies plan display properties. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
