TurnOut Entity.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    Autodesk.Civil.DatabaseServicesTurnout\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Turnout : Entity
```

#### VB

```
Public NotInheritable Class Turnout
	Inherits Entity
```

#### C++

```
public ref class Turnout sealed : public Entity
```

The Turnout type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AutomaticUpdate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e976fde9-83fa-c611-d8dd-19ad6b8efedb.htm) | Gets or sets the turnout update mode. True for dynamic turnout. False for static turnout. |
|  | [CatalogId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0013f2d6-afc5-ef03-a314-fbb70566663c.htm) | Gets the turnout catalog id. |
|  | [CatalogName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3e8deaee-c7e3-ea36-ee4b-2ee21652645b.htm) | Gets the turnout catalog name. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [MainAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6228439e-6942-90ad-d25f-4eb833939e59.htm) | Gets the turnout main alignment id. |
|  | [MainProfileId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a51bd21-cc2f-0b3c-0a7e-2129fa4e35f8.htm) | Gets the turnout main profile id. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm) | Gets or sets the Entity object's style Id.  (Inherited from [Entity](Entity.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [TurnoutDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7489f0e8-992f-8248-a2d0-de399fb4ca9a.htm) | Gets or sets the turnout Direction relative to the alignment direction. |
|  | [TurnoutModelName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/73ab6a5e-ec60-8404-6ec2-9b9ec3a18e4c.htm) | Gets or sets the turnout model. |
|  | [TurnoutOwnSide](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9bb42598-e4a5-f675-26db-16041ab0b3ca.htm) | Gets or sets the Side of the turnout itself. |
|  | [TurnoutSide](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a8bf066c-9f75-422d-7aa9-f1b2fec1dc33.htm) | Gets or sets the turnout Side relative to the alignment direction. |
|  | [TurnoutTypeName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ea425b62-64fc-82b5-58e2-e3d5941b266a.htm) | Gets the turnout type global name. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b06ae9f-579f-7b1b-67e7-b5097b557899.htm) | Create a turnout by creation parameters. |
|  | [GetAllTurnoutIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/81e09b49-3d04-c51d-b68c-41365c2ff515.htm) | Get all the turnouts in the drawing. |
|  | [GetAllTurnoutIdsOnAlignment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/19324e4e-ee04-821e-dfb5-5c4efe47361f.htm) | Get all the turnouts by main alignment id. |
|  | [GetCriticalPointLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/da0d63df-478f-841c-37ff-f89d7df9c0ef.htm) | Get critical point location by entry name and critical name. |
|  | [GetCriticalPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3abd7544-3a51-818d-3fca-02e84932526d.htm) | Get critical points names by entry name. |
|  | [GetCriticalPointStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7ec8039c-63da-058a-ca88-bf4cdc6cce31.htm) | Get critical point station by entry name and critical name. |
|  | [GetCriticalPointType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0f6fd781-ff06-908d-998a-1828f2d1c30f.htm) | Get critical point type by entry name and critical name. |
|  | [GetCustomParameters](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eefe7435-74c7-9026-7ff9-15f3abf6d6c6.htm) | Get all custom parameters from turnout settings. |
|  | [GetCustomParameterValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d13ee581-7352-e9e3-6488-99c7abf0275a.htm) | Get custom parameter value from turnout settings. |
|  | [GetDivertedAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/deeb7347-bba3-359a-b198-ae2e5b6292c2.htm) | Get diverted alignment id by entry name. |
|  | [GetDivertedProfileId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f713e5a1-b024-a04e-2fec-fb37501a5ab8.htm) | Get diverted profile id by entry name. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [IsCriticalPointStationEditable](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5bd3612f-1739-04dc-e2e7-e21688818579.htm) | Check if the critical point can be edited or moved. |
|  | [SetCriticalPointStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f75b3f60-6fa4-3072-9200-943711a3a954.htm) | Set station for a critical point. |
|  | [SetCustomParameterValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae93f824-2584-af83-dc64-780f2121cd68.htm) | Set custom parameter value into turnout settings. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
