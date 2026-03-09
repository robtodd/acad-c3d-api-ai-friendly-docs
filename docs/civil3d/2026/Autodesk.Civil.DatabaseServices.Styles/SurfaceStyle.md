The surface style class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesSurfaceStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SurfaceStyle : StyleBase
```

#### VB

```
Public NotInheritable Class SurfaceStyle
	Inherits StyleBase
```

#### C++

```
public ref class SurfaceStyle sealed : public StyleBase
```

The SurfaceStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [BoundaryStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64e2bdb5-e105-b5ce-58f6-e351e6f1c76b.htm) | Gets the style object that specifies properties for surface outer, show and hide boundaries/borders. |
|  | [ContourStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f88bbca-dd38-95e5-3fcd-10a558b7d433.htm) | Gets the style object that specifies properties for surface minor, major, depression, and user-defined contour lines. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [DirectionStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bea0380f-729e-239f-cbb3-e76ac236eab8.htm) | Gets the style object that specifies properties for surface direction analysis components. |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ElevationStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/057d0a82-901d-7425-8807-f2efee5caac4.htm) | Gets the style object that specifies properties for surface elevation analysis components. |
|  | [GridStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07217d87-e064-05f2-89bc-9e1cf1f2638d.htm) | Gets the style object that specifies properties for surface primary, secondary, and datum grid information. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [PointStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/88a5bd77-b1b6-897b-0565-a25ec16b8ba4.htm) | Gets the style object that specifies properties for surface point objects. |
|  | [SlopeArrowStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c90eaac-f6d8-b1a2-8b3f-0609945c0fc6.htm) | Gets the style object that specifies properties for the surface slope arrow analysis components. |
|  | [SlopeStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ff444a9-ae07-b0ee-81f4-2a8e5366659c.htm) | Gets the style object that specifies properties for surface slope analysis components. |
|  | [TriangleStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4ff86647-8ec9-ebfe-070c-f0f2dc923b8f.htm) | Gets the style object that specifies properties for the surface TIN face components. |
|  | [WatershedStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa9dd51d-c125-42f3-7bff-5526116fdfbf.htm) | Gets the style object that specifies properties for the various kinds of surface watershed analysis components. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92b7086-bb20-0bbc-2a98-ff3bd7ad063c.htm) | Gets the DisplayStyle object that specifies the surface component Model display color, layer, linetype, etc. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f5c66371-92a5-3f64-da37-4cab8c10bffc.htm) | Gets the DisplayStyle object that specifies the surface component Plan display color, layer, linetype, etc. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1987b545-c8bc-1dba-e734-c3aa0d336662.htm) | Gets the DisplayStyle object that specifies the surface component Section display color, layer, linetype, etc. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
